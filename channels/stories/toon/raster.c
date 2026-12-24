/* A small cartoon renderer: triangles into a G-buffer, a shadow map, flat cel shading, fog and dark
 * outlines. Colours in and out are sRGB-like 0..1; the picture comes out as BGR bytes.
 * Build: gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC raster.c -o raster.so -lm            */
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

typedef struct { float x, y, iw, a[9]; } SV;           /* screen vertex: world, normal, colour (all / w) */
typedef struct { SV v[3]; int32_t id; uint8_t mat; int x0, x1, y0, y1; } Tri;
typedef struct { float c[4], a[9]; } CV;               /* clip-space vertex */

#define BANDS 48
static inline int imin(int a, int b) { return a < b ? a : b; }
static inline int imax(int a, int b) { return a > b ? a : b; }
static inline float clampf(float v, float a, float b) { return v < a ? a : (v > b ? b : v); }
static inline float smooth(float a, float b, float v) { float t = clampf((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); }

static int clip_near(const CV *in, CV *out, float near)
{
    int n = 0;
    for (int i = 0; i < 3; i++) {
        const CV *p = &in[i], *q = &in[(i + 1) % 3];
        float dp = p->c[3] - near, dq = q->c[3] - near;
        if (dp >= 0) out[n++] = *p;
        if ((dp >= 0) != (dq >= 0)) {
            float t = dp / (dp - dq);
            CV *o = &out[n++];
            for (int k = 0; k < 4; k++) o->c[k] = p->c[k] + t * (q->c[k] - p->c[k]);
            for (int k = 0; k < 9; k++) o->a[k] = p->a[k] + t * (q->a[k] - p->a[k]);
        }
    }
    return n;
}

/* project one batch; returns the new number of screen triangles (tris must hold 2 per input triangle) */
int setup(Tri *tris, int count, int ntri, const float *pos, const float *nrm, const float *col,
          const int32_t *ids, const uint8_t *mats, const float *m, int w, int h)
{
    const float near = 0.05f;
    for (int t = 0; t < ntri; t++) {
        CV in[3], out[4];
        int outl = 1, outr = 1, outb = 1, outt = 1;
        for (int v = 0; v < 3; v++) {
            const float *p = pos + t * 9 + v * 3;
            for (int r = 0; r < 4; r++)
                in[v].c[r] = m[r * 4] * p[0] + m[r * 4 + 1] * p[1] + m[r * 4 + 2] * p[2] + m[r * 4 + 3];
            for (int k = 0; k < 3; k++) {
                in[v].a[k] = p[k];
                in[v].a[3 + k] = nrm[t * 9 + v * 3 + k];
                in[v].a[6 + k] = col[t * 9 + v * 3 + k];
            }
            outl &= in[v].c[0] < -in[v].c[3];
            outr &= in[v].c[0] > in[v].c[3];
            outb &= in[v].c[1] < -in[v].c[3];
            outt &= in[v].c[1] > in[v].c[3];
        }
        if (outl || outr || outb || outt) continue;
        int n = clip_near(in, out, near);
        for (int f = 1; f + 1 < n; f++) {
            Tri *T = &tris[count];
            const CV *c[3] = { &out[0], &out[f], &out[f + 1] };
            float lx = 1e9f, hx = -1e9f, ly = 1e9f, hy = -1e9f;
            for (int v = 0; v < 3; v++) {
                float iw = 1.0f / c[v]->c[3];
                T->v[v].x = (c[v]->c[0] * iw * 0.5f + 0.5f) * w;
                T->v[v].y = (0.5f - c[v]->c[1] * iw * 0.5f) * h;
                T->v[v].iw = iw;
                for (int k = 0; k < 9; k++) T->v[v].a[k] = c[v]->a[k] * iw;
                lx = fminf(lx, T->v[v].x); hx = fmaxf(hx, T->v[v].x);
                ly = fminf(ly, T->v[v].y); hy = fmaxf(hy, T->v[v].y);
            }
            T->x0 = imax(0, (int)floorf(lx)); T->x1 = imin(w - 1, (int)ceilf(hx));
            T->y0 = imax(0, (int)floorf(ly)); T->y1 = imin(h - 1, (int)ceilf(hy));
            if (T->x0 > T->x1 || T->y0 > T->y1) continue;
            T->id = ids[t]; T->mat = mats[t];
            count++;
        }
    }
    return count;
}

/* the part of row py that lies inside the triangle, from its three edge functions */
static inline int span(const float *a, const float *b, int x0, int x1, int *lo, int *hi)
{
    float l = (float)x0, r = (float)x1;
    for (int k = 0; k < 3; k++) {
        if (b[k] > 1e-12f) l = fmaxf(l, -a[k] / b[k]);
        else if (b[k] < -1e-12f) r = fminf(r, -a[k] / b[k]);
        else if (a[k] < 0) return 0;
    }
    *lo = imax(x0, (int)ceilf(l - 1e-4f));
    *hi = imin(x1, (int)floorf(r + 1e-4f));
    return *lo <= *hi;
}

void fill(const Tri *tris, int n, int w, int h, float *depth, float *world, float *normal, float *colour,
          int32_t *id, uint8_t *mat)
{
    #pragma omp parallel for schedule(dynamic, 1)
    for (int band = 0; band < BANDS; band++) {
        int from = band * h / BANDS, to = (band + 1) * h / BANDS;
        for (int i = from * w; i < to * w; i++) { depth[i] = 1e9f; id[i] = 0; mat[i] = 0; }
        for (int t = 0; t < n; t++) {
            const Tri *T = &tris[t];
            if (T->y1 < from || T->y0 >= to) continue;
            float x0 = T->v[0].x, y0 = T->v[0].y, x1 = T->v[1].x, y1 = T->v[1].y, x2 = T->v[2].x, y2 = T->v[2].y;
            float area = (x1 - x0) * (y2 - y0) - (y1 - y0) * (x2 - x0);
            if (fabsf(area) < 1e-8f) continue;
            float inv = 1.0f / area;
            int ys = imax(T->y0, from), ye = imin(T->y1, to - 1);
            for (int y = ys; y <= ye; y++) {
                float py = y + 0.5f;
                /* l1(x) = a1 + b1*x and so on, for integer x (pixel centre at x + 0.5) */
                float b1 = (y2 - y0) * inv, b2 = -(y1 - y0) * inv;
                float a1 = ((0.5f - x0) * (y2 - y0) - (py - y0) * (x2 - x0)) * inv;
                float a2 = ((x1 - x0) * (py - y0) - (y1 - y0) * (0.5f - x0)) * inv;
                float a[3] = { 1 - a1 - a2, a1, a2 }, b[3] = { -b1 - b2, b1, b2 };
                int lo, hi;
                if (!span(a, b, T->x0, T->x1, &lo, &hi)) continue;
                for (int x = lo; x <= hi; x++) {
                    float l1 = a1 + b1 * x, l2 = a2 + b2 * x, l0 = 1 - l1 - l2;
                    float iw = l0 * T->v[0].iw + l1 * T->v[1].iw + l2 * T->v[2].iw;
                    float z = 1.0f / iw;
                    int i = y * w + x;
                    if (z >= depth[i]) continue;
                    depth[i] = z;
                    for (int k = 0; k < 3; k++) {
                        world[i * 3 + k] = (l0 * T->v[0].a[k] + l1 * T->v[1].a[k] + l2 * T->v[2].a[k]) * z;
                        normal[i * 3 + k] = (l0 * T->v[0].a[3 + k] + l1 * T->v[1].a[3 + k] + l2 * T->v[2].a[3 + k]) * z;
                        colour[i * 3 + k] = (l0 * T->v[0].a[6 + k] + l1 * T->v[1].a[6 + k] + l2 * T->v[2].a[6 + k]) * z;
                    }
                    id[i] = T->id;
                    mat[i] = T->mat;
                }
            }
        }
    }
}

/* depth seen from the sun: lm is 3x4 (right, up, away), each row giving a coordinate in -1..1 or metres */
void shadow_map(int ntri, const float *pos, const uint8_t *mats, const float *lm, float *smap, int size)
{
    #pragma omp parallel for schedule(dynamic, 1)
    for (int band = 0; band < BANDS; band++) {
        int from = band * size / BANDS, to = (band + 1) * size / BANDS;
        for (int t = 0; t < ntri; t++) {
            if (mats[t] == 8 || mats[t] == 1) continue;          /* clouds and lights cast nothing */
            float x[3], y[3], z[3];
            for (int v = 0; v < 3; v++) {
                const float *p = pos + t * 9 + v * 3;
                x[v] = ((lm[0] * p[0] + lm[1] * p[1] + lm[2] * p[2] + lm[3]) * 0.5f + 0.5f) * size;
                y[v] = ((lm[4] * p[0] + lm[5] * p[1] + lm[6] * p[2] + lm[7]) * 0.5f + 0.5f) * size;
                z[v] = lm[8] * p[0] + lm[9] * p[1] + lm[10] * p[2] + lm[11];
            }
            int ly = imax(from, (int)floorf(fminf(y[0], fminf(y[1], y[2]))));
            int hy = imin(to - 1, (int)ceilf(fmaxf(y[0], fmaxf(y[1], y[2]))));
            int lx = imax(0, (int)floorf(fminf(x[0], fminf(x[1], x[2]))));
            int hx = imin(size - 1, (int)ceilf(fmaxf(x[0], fmaxf(x[1], x[2]))));
            if (ly > hy || lx > hx) continue;
            float area = (x[1] - x[0]) * (y[2] - y[0]) - (y[1] - y[0]) * (x[2] - x[0]);
            if (fabsf(area) < 1e-8f) continue;
            float inv = 1.0f / area;
            for (int py = ly; py <= hy; py++) {
                float cy = py + 0.5f;
                for (int px = lx; px <= hx; px++) {
                    float cx = px + 0.5f;
                    float l1 = ((cx - x[0]) * (y[2] - y[0]) - (cy - y[0]) * (x[2] - x[0])) * inv;
                    float l2 = ((x[1] - x[0]) * (cy - y[0]) - (y[1] - y[0]) * (cx - x[0])) * inv;
                    float l0 = 1 - l1 - l2;
                    if (l0 < -1e-4f || l1 < -1e-4f || l2 < -1e-4f) continue;
                    float d = l0 * z[0] + l1 * z[1] + l2 * z[2];
                    if (d < smap[py * size + px]) smap[py * size + px] = d;
                }
            }
        }
    }
}

static inline float hash3(int x, int y, int z)
{
    uint32_t h = (uint32_t)x * 374761393u + (uint32_t)y * 668265263u + (uint32_t)z * 1440662683u;
    h = (h ^ (h >> 13)) * 1274126177u;
    return (float)((h ^ (h >> 16)) & 0xffffff) / 16777215.0f;
}

static float vnoise(float x, float y, float z)
{
    int ix = (int)floorf(x), iy = (int)floorf(y), iz = (int)floorf(z);
    float fx = x - ix, fy = y - iy, fz = z - iz;
    fx = fx * fx * (3 - 2 * fx); fy = fy * fy * (3 - 2 * fy); fz = fz * fz * (3 - 2 * fz);
    float v = 0;
    for (int k = 0; k < 8; k++) {
        int dx = k & 1, dy = (k >> 1) & 1, dz = k >> 2;
        v += hash3(ix + dx, iy + dy, iz + dz) * (dx ? fx : 1 - fx) * (dy ? fy : 1 - fy) * (dz ? fz : 1 - fz);
    }
    return v;
}

/* painted detail: bark streaks, wood grain, rock speckle and so on */
static inline float pattern(int mat, const float *p)
{
    float s;
    switch (mat) {
    case 2:  s = vnoise(p[0] * 13, p[1] * 1.3f, p[2] * 13); return s > 0.62f ? 0.76f : (s < 0.3f ? 1.1f : 1.0f);
    case 3:  s = vnoise(p[0] * 2.0f, p[1] * 26, p[2] * 26); return s > 0.66f ? 0.82f : 1.0f;
    case 4:  s = vnoise(p[0] * 3.5f, p[1] * 3.5f, p[2] * 3.5f);
             return (s > 0.55f ? 1.06f : 0.93f) * (vnoise(p[0] * 17, p[1] * 17, p[2] * 17) > 0.72f ? 0.86f : 1.0f);
    case 5:  return 0.97f + 0.05f * vnoise(p[0] * 1.7f, p[1] * 1.7f, p[2] * 1.7f);
    case 7:  return 0.86f + 0.3f * vnoise(p[0] * 5, p[1] * 5, p[2] * 5);
    case 9:  s = vnoise(p[0] * 2.2f, p[1] * 2.2f, p[2] * 2.2f);
             return (s > 0.6f ? 0.93f : 1.02f) * (vnoise(p[0] * 21, p[1] * 21, p[2] * 21) > 0.76f ? 0.88f : 1.0f);
    case 10: return 0.96f + 0.08f * vnoise(p[0] * 30, p[1] * 30, p[2] * 30);
    case 11: s = vnoise(p[0] * 3.1f, p[1] * 3.1f, p[2] * 3.1f);   /* beach sand */
             return (s > 0.58f ? 0.955f : 1.02f) * (vnoise(p[0] * 34, p[1] * 34, p[2] * 34) > 0.74f ? 0.90f : 1.0f);
    default: return 1.0f;
    }
}

/* par: 0 eye, 3 to-sun, 6 sun, 9 sky light, 12 ground light, 15 sky top, 18 sky low, 21 fog colour,
 *      24 fog start, 25 fog scale, 26 fog most, 27 shadow bias  (colours are RGB) */
void shade(int w, int h, const float *depth, const float *world, const float *normal, const float *colour,
           const int32_t *id, const uint8_t *mat, const float *smap, int size, const float *lm,
           const float *par, int line, uint8_t *out)
{
    const float *eye = par, *L = par + 3, *sun = par + 6, *sky = par + 9, *ground = par + 12,
                *top = par + 15, *low = par + 18, *fog = par + 21;
    float fog_start = par[24], fog_scale = par[25], fog_most = par[26], bias = par[27];
    #pragma omp parallel for schedule(dynamic, 8)
    for (int y = 0; y < h; y++) {
        float v = clampf((float)y / h * 1.45f, 0, 1);
        for (int x = 0; x < w; x++) {
            int i = y * w + x;
            float c[3];
            if (!id[i]) {
                for (int k = 0; k < 3; k++) c[k] = top[k] + (low[k] - top[k]) * v;
            } else {
                const float *P = world + i * 3, *A = colour + i * 3;
                float N[3] = { normal[i * 3], normal[i * 3 + 1], normal[i * 3 + 2] };
                float len = sqrtf(N[0] * N[0] + N[1] * N[1] + N[2] * N[2]) + 1e-9f;
                N[0] /= len; N[1] /= len; N[2] /= len;
                float V[3] = { eye[0] - P[0], eye[1] - P[1], eye[2] - P[2] };
                if (N[0] * V[0] + N[1] * V[1] + N[2] * V[2] < 0) { N[0] = -N[0]; N[1] = -N[1]; N[2] = -N[2]; }
                int m = mat[i];
                if (m == 1) {
                    for (int k = 0; k < 3; k++) c[k] = A[k];
                } else {
                    float lx = ((lm[0] * P[0] + lm[1] * P[1] + lm[2] * P[2] + lm[3]) * 0.5f + 0.5f) * size;
                    float ly = ((lm[4] * P[0] + lm[5] * P[1] + lm[6] * P[2] + lm[7]) * 0.5f + 0.5f) * size;
                    float lz = lm[8] * P[0] + lm[9] * P[1] + lm[10] * P[2] + lm[11];
                    float ndl = N[0] * L[0] + N[1] * L[1] + N[2] * L[2];
                    float seen = 1.0f;
                    if (m != 8 && lx > 3 && ly > 3 && lx < size - 4 && ly < size - 4) {
                        float b = bias * (1.0f + 2.5f * (1.0f - fabsf(ndl)));
                        int hit = 0;
                        for (int dy = -1; dy <= 1; dy++)
                            for (int dx = -1; dx <= 1; dx++)
                                hit += lz - b > smap[((int)ly + dy * 2) * size + (int)lx + dx * 2];
                        seen = 1.0f - hit / 9.0f;
                    }
                    float direct = 0.62f * smooth(-0.02f, 0.10f, ndl) + 0.38f * smooth(0.50f, 0.62f, ndl);
                    direct *= seen;
                    float up = N[1] * 0.5f + 0.5f;
                    float detail = pattern(m, P);
                    for (int k = 0; k < 3; k++) {
                        float light = ground[k] + (sky[k] - ground[k]) * up + sun[k] * direct;
                        if (m == 8) light = 0.86f + 0.16f * smooth(-0.3f, 0.5f, ndl);
                        c[k] = A[k] * detail * light;
                    }
                }
                float d = depth[i];
                float f = fog_most * (1.0f - expf(-fmaxf(0.0f, d - fog_start) / fog_scale));
                for (int k = 0; k < 3; k++) c[k] += (fog[k] - c[k]) * f;
            }
            /* outline: drawn on the far side of anything nearer, and along sharp folds */
            if (line > 0) {
                float a = 0.0f;
                float dc = id[i] ? depth[i] : 1e9f;
                float near_d = dc;
                const int ox[4] = { line, -line, 0, 0 }, oy[4] = { 0, 0, line, -line };
                for (int n = 0; n < 4; n++) {
                    int xx = x + ox[n], yy = y + oy[n];
                    if (xx < 0 || yy < 0 || xx >= w || yy >= h) continue;
                    int j = yy * w + xx;
                    if (!id[j] || mat[j] == 8 || mat[j] == 1) continue;
                    float dq = depth[j];
                    if (id[j] != id[i]) {
                        /* nearer neighbour, or two parts meeting (inked on one side only) */
                        if (dq < dc - 0.004f * dq || (dq < dc + 0.004f * dq && id[j] > id[i])) {
                            a = 1.0f; near_d = fminf(near_d, dq);
                        }
                    } else if (mat[i] != 7 && mat[i] != 5 && n < 4) {
                        float dot = normal[i * 3] * normal[j * 3] + normal[i * 3 + 1] * normal[j * 3 + 1]
                                  + normal[i * 3 + 2] * normal[j * 3 + 2];
                        float la = normal[i * 3] * normal[i * 3] + normal[i * 3 + 1] * normal[i * 3 + 1]
                                 + normal[i * 3 + 2] * normal[i * 3 + 2];
                        float lb = normal[j * 3] * normal[j * 3] + normal[j * 3 + 1] * normal[j * 3 + 1]
                                 + normal[j * 3 + 2] * normal[j * 3 + 2];
                        if (dot < 0.42f * sqrtf(la * lb)) { a = fmaxf(a, 0.55f); near_d = fminf(near_d, dc); }
                    }
                }
                if (a > 0) {
                    float f = fog_most * (1.0f - expf(-fmaxf(0.0f, near_d - fog_start) / fog_scale));
                    a *= 0.92f * (1.0f - f);
                    const float ink[3] = { 0.16f, 0.09f, 0.07f };
                    for (int k = 0; k < 3; k++) c[k] += (ink[k] - c[k]) * a;
                }
            }
            uint8_t *o = out + i * 3;
            o[0] = (uint8_t)(clampf(c[2], 0, 1) * 255.0f + 0.5f);
            o[1] = (uint8_t)(clampf(c[1], 0, 1) * 255.0f + 0.5f);
            o[2] = (uint8_t)(clampf(c[0], 0, 1) * 255.0f + 0.5f);
        }
    }
}

int tri_size(void) { return (int)sizeof(Tri); }
