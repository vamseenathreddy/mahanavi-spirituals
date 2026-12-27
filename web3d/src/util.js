import * as THREE from 'three';

// 1920x1080, or 1080x1920 for a vertical Short (setSize is called before anything is drawn)
export let W = 1920, H = 1080;
export function setSize(w, h) { W = w; H = h; }
export const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
export const clamp01 = x => Math.max(0, Math.min(1, x));
export const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
export const lerp = (a, b, k) => a + (b - a) * k;
export const smooth = x => { x = clamp01(x); return x * x * (3 - 2 * x); };
export const smoother = x => { x = clamp01(x); return x * x * x * (x * (x * 6 - 15) + 10); };
export const outCubic = x => 1 - Math.pow(1 - clamp01(x), 3);
export const outQuint = x => 1 - Math.pow(1 - clamp01(x), 5);
export const inCubic = x => Math.pow(clamp01(x), 3);
// progress of something that starts at t0 and takes d seconds
export const prog = (t, t0, d, e = smoother) => (t0 === undefined || t0 === null ? 0 : e((t - t0) / Math.max(1e-3, d)));
// in at t0, out at t1
export const inOut = (t, t0, t1, di = 0.6, dd = 0.45) => Math.min(prog(t, t0, di, outCubic), 1 - prog(t, t1 - dd, dd, smooth));
export function rng(seed) { let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
export const hash = s => { let h = 2166136261; for (const c of String(s)) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return h >>> 0; };
export const css = c => '#' + new THREE.Color(c).getHexString();

export function canvas(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; }
export function tex(cv, srgb = true, aniso = 8) { const t = new THREE.CanvasTexture(cv); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = aniso; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; return t; }
export function rr(g, x, y, w, h, r) { g.beginPath(); g.roundRect(x, y, w, h, r); }
export function fitText(g, txt, max, px, weight = 600, fam = 'Inter', min = 14) { let s = px; do { g.font = `${weight} ${s}px "${fam}"`; if (g.measureText(txt).width <= max) break; s -= 1; } while (s > min); return s; }
export function wrap(g, txt, max) { const out = []; let line = ''; for (const w of String(txt).split(/\s+/)) { const n = line ? line + ' ' + w : w; if (g.measureText(n).width > max && line) { out.push(line); line = w; } else line = n; } if (line) out.push(line); return out; }

const LOAD = new THREE.TextureLoader(), cache = new Map();
export function loadTex(url, srgb = true) {
  const k = url + srgb; if (cache.has(k)) return cache.get(k);
  const p = LOAD.loadAsync(url).then(t => { t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.anisotropy = 8; return t; });
  cache.set(k, p); return p;
}

// fine grain used as roughness variation so no surface looks like plain plastic
let _grain; export function grainTex() {
  if (_grain) return _grain; const [c, g] = canvas(512, 512), r = rng(11), im = g.createImageData(512, 512);
  for (let i = 0; i < 512 * 512; i++) { const v = 170 + r() * 60; im.data[i * 4] = im.data[i * 4 + 1] = im.data[i * 4 + 2] = v; im.data[i * 4 + 3] = 255; }
  g.putImageData(im, 0, 0);
  g.globalAlpha = 0.25; for (let i = 0; i < 160; i++) { g.strokeStyle = r() < 0.5 ? '#fff' : '#555'; g.lineWidth = r() * 1.2; g.beginPath(); const x = r() * 512, y = r() * 512; g.moveTo(x, y); g.lineTo(x + (r() - .5) * 160, y + (r() - .5) * 40); g.stroke(); }
  _grain = new THREE.CanvasTexture(c); _grain.wrapS = _grain.wrapT = THREE.RepeatWrapping; _grain.anisotropy = 8; return _grain;
}

export function roundedRectShape(w, h, r) {
  const s = new THREE.Shape(), x = -w / 2, y = -h / 2;
  s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.absarc(x + w - r, y + r, r, -Math.PI / 2, 0); s.lineTo(x + w, y + h - r); s.absarc(x + w - r, y + h - r, r, 0, Math.PI / 2);
  s.lineTo(x + r, y + h); s.absarc(x + r, y + h - r, r, Math.PI / 2, Math.PI); s.lineTo(x, y + r); s.absarc(x + r, y + r, r, Math.PI, Math.PI * 1.5); return s;
}
// flat rounded rectangle with 0..1 UVs (screens, labels, cards)
export function roundedPlane(w, h, r, seg = 10) {
  const g = new THREE.ShapeGeometry(roundedRectShape(w, h, r), seg), p = g.attributes.position, uv = g.attributes.uv;
  for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / w + 0.5, p.getY(i) / h + 0.5); return g;
}
// rounded slab with a soft bevelled edge
export function slab(w, h, d, r, bevel = 0.02, seg = 10) {
  const g = new THREE.ExtrudeGeometry(roundedRectShape(w - 2 * bevel, h - 2 * bevel, Math.max(0.001, r - bevel)), { depth: Math.max(0.0005, d - 2 * bevel), bevelEnabled: true, bevelSize: bevel, bevelThickness: bevel, bevelSegments: 4, curveSegments: seg });
  g.translate(0, 0, -(d - 2 * bevel) / 2); g.computeVertexNormals(); return g;
}
export function dispose(o) { o.traverse(m => { m.geometry && m.geometry.dispose(); const a = m.material ? (Array.isArray(m.material) ? m.material : [m.material]) : []; a.forEach(x => { for (const k in x) if (x[k] && x[k].isTexture && !x[k].__keep) x[k].dispose(); x.dispose(); }); }); }
