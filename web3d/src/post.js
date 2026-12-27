// Film-style finish: HDR render, soft bloom, depth of field, ACES tone curve, grade, vignette and fine grain.
import * as THREE from 'three';

const VS = `out vec2 uv; void main(){ uv=vec2((gl_VertexID<<1)&2, gl_VertexID&2); gl_Position=vec4(uv*2.-1.,0.,1.); }`;
const pass = (fs, uniforms, extra = {}) => new THREE.RawShaderMaterial({ glslVersion: THREE.GLSL3, vertexShader: 'precision highp float; precision highp int;\n' + VS, fragmentShader: 'precision highp float; precision highp int; precision highp sampler2D; in vec2 uv; out vec4 o;\n' + fs, uniforms, depthTest: false, depthWrite: false, ...extra });

export class Post {
  constructor(renderer, w, h) {
    this.r = renderer; this.w = w; this.h = h;
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(9), 3));
    this.tri = new THREE.Mesh(geo, null); this.tri.frustumCulled = false; this.sc = new THREE.Scene(); this.sc.add(this.tri); this.cam = new THREE.Camera();
    const F = { type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, depthBuffer: false };
    this.main = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, samples: 4, depthTexture: new THREE.DepthTexture(w, h, THREE.UnsignedIntType) });
    this.half = new THREE.WebGLRenderTarget(w >> 1, h >> 1, F); this.q1 = new THREE.WebGLRenderTarget(Math.round(w / 3.2), Math.round(h / 3.2), F); this.q2 = new THREE.WebGLRenderTarget(this.q1.width, this.q1.height, F);
    this.mips = []; let a = w >> 1, b = h >> 1; for (let i = 0; i < 6; i++) { this.mips.push([new THREE.WebGLRenderTarget(a, b, F), new THREE.WebGLRenderTarget(a, b, F)]); a = Math.max(2, a >> 1); b = Math.max(2, b >> 1); }
    this.out = [0, 1].map(() => new THREE.WebGLRenderTarget(w, h, { type: THREE.UnsignedByteType, depthBuffer: false }));
    const T = v => ({ value: v });
    this.mPre = pass(`uniform sampler2D t; uniform vec2 px; uniform float thr;
      vec3 f(vec2 d){ vec3 c=min(texture(t,uv+d*px).rgb,vec3(40.)); float l=max(c.r,max(c.g,c.b)); return c*max(0.,l-thr)/max(l,1e-4)/(1.+l*.12); }
      void main(){ o=vec4((f(vec2(-1,-1))+f(vec2(1,-1))+f(vec2(-1,1))+f(vec2(1,1)))*.25,1.); }`, { t: T(null), px: T(new THREE.Vector2()), thr: T(1) });
    this.mDown = pass(`uniform sampler2D t; uniform vec2 px; void main(){ vec3 c=texture(t,uv).rgb*4.; c+=texture(t,uv+px*vec2(1,1)).rgb+texture(t,uv+px*vec2(-1,1)).rgb+texture(t,uv+px*vec2(1,-1)).rgb+texture(t,uv+px*vec2(-1,-1)).rgb; o=vec4(c/8.,1.); }`, { t: T(null), px: T(new THREE.Vector2()) });
    this.mUp = pass(`uniform sampler2D t, b; uniform vec2 px; uniform float k; void main(){ vec3 c=texture(t,uv+px*vec2(-2,0)).rgb+texture(t,uv+px*vec2(2,0)).rgb+texture(t,uv+px*vec2(0,2)).rgb+texture(t,uv+px*vec2(0,-2)).rgb;
      c+=2.*(texture(t,uv+px*vec2(-1,1)).rgb+texture(t,uv+px*vec2(1,1)).rgb+texture(t,uv+px*vec2(1,-1)).rgb+texture(t,uv+px*vec2(-1,-1)).rgb); o=vec4(texture(b,uv).rgb+c/12.*k,1.); }`, { t: T(null), b: T(null), px: T(new THREE.Vector2()), k: T(1) });
    const LIN = `uniform sampler2D d; uniform float near, far, focus, ap; float lin(vec2 u){ float z=texture(d,u).r*2.-1.; return 2.*near*far/(far+near-z*(far-near)); }
      float coc(float z){ return clamp((1./focus-1./z)*ap,-1.,1.); }`;
    this.mCoc = pass(LIN + `uniform sampler2D t; uniform vec2 px; void main(){ vec3 c=vec3(0.); float w=0.; float k=coc(lin(uv)); for(int i=0;i<4;i++){ vec2 q=uv+px*(vec2(i&1,i>>1)-.5); vec3 s=min(texture(t,q).rgb,vec3(30.)); float l=1./(1.+max(s.r,max(s.g,s.b))*.25); c+=s*l; w+=l; } o=vec4(c/w,k); }`,
      { t: T(null), d: T(null), px: T(new THREE.Vector2()), near: T(.1), far: T(100), focus: T(5), ap: T(0) });
    this.mQ = pass(`uniform sampler2D t; uniform vec2 px; void main(){ vec4 c=vec4(0.); for(int i=0;i<4;i++){ vec4 s=texture(t,uv+px*(vec2(i&1,i>>1)-.5)*1.5); c+=s; } o=c*.25; }`, { t: T(null), px: T(new THREE.Vector2()) });
    // round, even bokeh: 4 rings on a small target, so highlights become clean discs
    this.mDof = pass(`uniform sampler2D t; uniform vec2 px; uniform float R; void main(){ vec4 c=texture(t,uv); float ca=abs(c.a)*R; vec3 s=c.rgb; float n=1.; float mx=ca;
      for(int r=1;r<=4;r++){ float rad=float(r)*R*.25; int N=r*7; for(int i=0;i<N;i++){ float a=(float(i)+float(r)*.5)*6.2831853/float(N); vec4 k=texture(t,uv+vec2(cos(a),sin(a))*rad*px); float sz=abs(k.a)*R; if(k.a>c.a+.02) sz=min(sz,ca*1.6); float m=smoothstep(rad-R*.22,rad+R*.04,sz); s+=k.rgb*m; n+=m; mx=max(mx,sz*m); } } o=vec4(s/n,mx/R); }`, { t: T(null), px: T(new THREE.Vector2()), R: T(8) });
    this.mFin = pass(LIN + `uniform sampler2D t, bl, df; uniform float flat_; uniform float bloom, expo, sat, con, vig, grain, seed, dim, warm; uniform bool dof; uniform vec3 lift, gain;
      vec3 rrt(vec3 v){ vec3 a=v*(v+.0245786)-.000090537; vec3 b=v*(.983729*v+.4329510)+.238081; return a/b; }
      vec3 aces(vec3 c){ const mat3 A=mat3(.59719,.07600,.02840,.35458,.90834,.13383,.04823,.01566,.83777); const mat3 B=mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602); return clamp(B*rrt(A*(c/.6)),0.,1.); }
      float h(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
      void main(){ vec3 c=texture(t,uv).rgb; if(dof){ vec2 e=.6/vec2(textureSize(df,0)); vec4 b=(texture(df,uv+e)+texture(df,uv-e)+texture(df,uv+vec2(e.x,-e.y))+texture(df,uv+vec2(-e.x,e.y)))*.25; float k=abs(coc(lin(uv))); c=mix(c,b.rgb,smoothstep(.05,.30,max(k,b.a*.85))); }
        c+=texture(bl,uv).rgb*bloom; c*=expo; c=c*gain+lift*.01; vec2 q=uv-.5; float v=1.-vig*smoothstep(.12,.72,dot(q,q)*1.6); c*=v; c=mix(aces(c),clamp(c/(1.+max(vec3(0.),c-.82)*.9),0.,1.),flat_);
        c=pow(c,vec3(1./2.2)); float l=dot(c,vec3(.2126,.7152,.0722)); c=mix(vec3(l),c,sat); c=(c-.5)*con+.5; c=mix(c,c*vec3(1.05,1.,.92),warm); c*=1.-dim;
        c+=(h(gl_FragCoord.xy+seed)-.5)*grain; o=vec4(clamp(c,0.,1.),1.); }`,
      { flat_: T(0), t: T(null), bl: T(null), df: T(null), d: T(null), near: T(.1), far: T(100), focus: T(5), ap: T(0), dof: T(false), bloom: T(.6), expo: T(1), sat: T(1.06), con: T(1.04), vig: T(.75), grain: T(.028), seed: T(0), dim: T(0), warm: T(0), lift: T(new THREE.Vector3()), gain: T(new THREE.Vector3(1, 1, 1)) });
    this.mMix = pass(`uniform sampler2D a, b; uniform float k; void main(){ vec3 A=texture(a,uv).rgb, B=texture(b,uv).rgb; o=vec4(mix(A,B,k),1.); }`, { a: T(null), b: T(null), k: T(0) });
    this.mCopy = pass(`uniform sampler2D t; void main(){ o=vec4(texture(t,uv).rgb,1.); }`, { t: T(null) });
  }
  run(m, target) { this.tri.material = m; this.r.setRenderTarget(target); this.r.render(this.sc, this.cam); }
  // draw one 3D scene, finished, into this.out[slot]
  draw(scene, cam, look, slot, seed) {
    const r = this.r; r.setRenderTarget(this.main); r.setClearColor(0x000000, 1); r.clear(); r.render(scene, cam);
    const u = this.mFin.uniforms, bl = look.bloom ?? .6;
    const p = this.mPre.uniforms; p.t.value = this.main.texture; p.px.value.set(.5 / this.w, .5 / this.h); p.thr.value = look.threshold ?? 1; this.run(this.mPre, this.mips[0][0]);
    for (let i = 1; i < this.mips.length; i++) { const s = this.mips[i - 1][0], q = this.mDown.uniforms; q.t.value = s.texture; q.px.value.set(.5 / s.width * 2, .5 / s.height * 2); this.run(this.mDown, this.mips[i][0]); }
    let last = this.mips[this.mips.length - 1][0]; for (let i = this.mips.length - 2; i >= 0; i--) { const q = this.mUp.uniforms; q.t.value = last.texture; q.b.value = this.mips[i][0].texture; q.px.value.set(.5 / last.width, .5 / last.height); q.k.value = look.spread ?? .92; this.run(this.mUp, this.mips[i][1]); last = this.mips[i][1]; }
    const dof = (look.aperture || 0) > 0; u.dof.value = dof;
    if (dof) {
      const c = this.mCoc.uniforms; c.t.value = this.main.texture; c.d.value = this.main.depthTexture; c.px.value.set(1 / this.w, 1 / this.h);
      for (const q of [c, u]) { q.near.value = cam.near; q.far.value = cam.far; q.focus.value = look.focus; q.ap.value = look.aperture; }
      u.d.value = this.main.depthTexture; this.run(this.mCoc, this.half); const q3 = this.mQ.uniforms; q3.t.value = this.half.texture; q3.px.value.set(1 / this.half.width, 1 / this.half.height); this.run(this.mQ, this.q1); const g = this.mDof.uniforms; g.t.value = this.q1.texture; g.px.value.set(1 / this.q1.width, 1 / this.q1.height); g.R.value = 8 * Math.min(this.w, this.h) / 1080; this.run(this.mDof, this.q2); u.df.value = this.q2.texture;
    }
    u.flat_.value = look.flat ?? 0; u.t.value = this.main.texture; u.bl.value = last.texture; u.bloom.value = bl * .34; u.expo.value = look.exposure ?? 1; u.sat.value = look.sat ?? 1.06; u.con.value = look.contrast ?? 1.05; u.vig.value = look.vignette ?? .75; u.grain.value = look.grain ?? .026; u.warm.value = look.warm ?? 0;
    u.dim.value = look.dim ?? 0; u.seed.value = seed; u.lift.value.fromArray(look.lift || [0, 0, 0]); u.gain.value.fromArray(look.gain || [1, 1, 1]);
    this.run(this.mFin, this.out[slot]);
  }
  present(k = 0) { if (k <= 0) { this.mCopy.uniforms.t.value = this.out[0].texture; this.run(this.mCopy, null); } else { const u = this.mMix.uniforms; u.a.value = this.out[0].texture; u.b.value = this.out[1].texture; u.k.value = k; this.run(this.mMix, null); } }
}
