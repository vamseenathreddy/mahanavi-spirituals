// A believable data-center aisle: racks of servers, drives and switches with blinking lights, polished floor, cable trays. The camera walks from rack to rack.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import { V, canvas, tex, rng, prog, smooth, smoother, outCubic, lerp, clamp01, grainTex, rr } from '../util.js';
import { pose } from '../cam.js';

const FX = .92, PITCH = .64, HT = 2.12;      // x of the rack fronts, spacing, height
let FACES = null;
function faces() {      // four different rack fronts: colour, light and blink maps
  if (FACES) return FACES; FACES = [];
  for (let k = 0; k < 4; k++) {
    const w = 768, h = 2688, U = h / 42, r = rng(40 + k * 7), [c, g] = canvas(w, h), [e, q] = canvas(w, h), [b, m] = canvas(w, h); g.fillStyle = '#07080b'; g.fillRect(0, 0, w, h); q.fillStyle = '#000'; q.fillRect(0, 0, w, h); m.fillStyle = '#000'; m.fillRect(0, 0, w, h);
    const led = (x, y, a, z, col, blink) => { q.fillStyle = col; q.fillRect(x, y, a, z); g.fillStyle = col; g.fillRect(x, y, a, z); const v = blink ? 40 + Math.floor(r() * 215) : 0; m.fillStyle = `rgb(${v},${v},${v})`; m.fillRect(x - 3, y - 3, a + 6, z + 6); };
    let u = 0; const pal = ['#46ff9c', '#58b6ff', '#58b6ff', '#ffb54a'];
    while (u < 42) {
      const y = u * U, z = r(); let n = z < .30 ? 1 : z < .72 ? 2 : z < .84 ? 1 : z < .92 ? 4 : 1; if (u + n > 42) n = 1; const H0 = n * U - 5; const kind = z < .30 ? 'one' : z < .72 ? 'disk' : z < .84 ? 'switch' : z < .92 ? 'blade' : 'blank';
      const gr = g.createLinearGradient(0, y, 0, y + H0); gr.addColorStop(0, '#5a616e'); gr.addColorStop(.06, '#393f4a'); gr.addColorStop(.9, '#2b3038'); gr.addColorStop(1, '#101216'); g.fillStyle = gr; rr(g, 12, y + 2, w - 24, H0, 5); g.fill();
      g.fillStyle = '#3a404b'; g.fillRect(14, y + 8, 30, H0 - 12); g.fillRect(w - 44, y + 8, 30, H0 - 12); g.fillStyle = '#0a0b0e'; for (const X of [29, w - 29]) { g.beginPath(); g.arc(X, y + 18, 5, 0, 7); g.arc(X, y + H0 - 10, 5, 0, 7); g.fill(); }
      if (kind === 'one') { g.fillStyle = '#06070a'; for (let x = 60; x < w - 210; x += 11) for (let j = 0; j < 4; j++) { g.beginPath(); g.arc(x + (j % 2) * 5.5, y + 16 + j * 10.5, 3.7, 0, 7); g.fill(); } g.fillStyle = '#242932'; rr(g, w - 196, y + 12, 140, H0 - 22, 4); g.fill(); for (let j = 0; j < 5; j++) if (r() < .8) led(w - 184 + j * 22, y + H0 / 2 - 5, 11, 8, pal[Math.floor(r() * 4)], r() < .8); led(w - 74, y + H0 / 2 - 6, 10, 10, '#39a7ff', false); }
      if (kind === 'disk') { const N = 12, dw = (w - 120) / N; for (let j = 0; j < N; j++) { const x = 58 + j * dw; const g2 = g.createLinearGradient(x, 0, x + dw, 0); g2.addColorStop(0, '#565e6b'); g2.addColorStop(.5, '#363c46'); g2.addColorStop(1, '#1a1d23'); g.fillStyle = g2; rr(g, x + 2, y + 10, dw - 4, H0 - 18, 4); g.fill(); g.fillStyle = '#050608'; for (let a = 0; a < 7; a++) rr(g, x + 10, y + 24 + a * 9, dw - 20, 4.6, 2), g.fill(); g.fillStyle = '#4a515e'; g.fillRect(x + 8, y + H0 - 34, dw - 16, 5); if (r() < .93) led(x + dw / 2 - 5, y + H0 - 22, 10, 7, r() < .52 ? '#46ff9c' : r() < .86 ? '#5cb8ff' : '#ffb54a', r() < .75); } }
      if (kind === 'switch') { g.fillStyle = '#3b424e'; g.fillRect(52, y + 6, w - 104, H0 - 10); for (let j = 0; j < 24; j++) for (let a = 0; a < 2; a++) { const x = 62 + j * 24.2 + Math.floor(j / 6) * 8, yy = y + 13 + a * 23; g.fillStyle = '#020203'; g.fillRect(x, yy, 18, 16); g.fillStyle = '#8b7a3a'; g.fillRect(x + 3, yy + (a ? 1 : 12), 12, 2.4); if (r() < .72) led(x + 3, yy + (a ? 17 : -5), 5, 4, '#3dff91', r() < .9); if (r() < .3) led(x + 11, yy + (a ? 17 : -5), 5, 4, '#ffb02e', true); } }
      if (kind === 'blade') { const N = 8, dw = (w - 116) / N; for (let j = 0; j < N; j++) { const x = 56 + j * dw; g.fillStyle = '#3a404b'; rr(g, x + 2, y + 10, dw - 5, H0 - 18, 6); g.fill(); g.fillStyle = '#050608'; for (let a = 0; a < 17; a++) for (let v = 0; v < 5; v++) { g.beginPath(); g.arc(x + 14 + v * 11.5 + (a % 2) * 5, y + 26 + a * 10, 3.6, 0, 7); g.fill(); } g.fillStyle = '#59616f'; rr(g, x + 14, y + H0 - 56, dw - 30, 9, 4); g.fill(); for (let a = 0; a < 3; a++) led(x + 16 + a * 17, y + H0 - 30, 9, 9, a === 2 ? '#46ff9c' : '#5cb8ff', r() < .7); } }
      if (kind === 'blank') { g.fillStyle = '#2a2f37'; g.fillRect(52, y + 6, w - 104, H0 - 10); }
      u += n;
    }
    const map = tex(c), em = tex(e), bl = tex(b, false); [map, em, bl].forEach(t => { t.anisotropy = 12; }); FACES.push({ map, em, bl });
  }
  return FACES;
}
const BLINK = (mat, T, extra = '') => { mat.onBeforeCompile = s => { s.uniforms.uT = T; s.uniforms.uBl = { value: mat.userData.bl }; s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uT; uniform sampler2D uBl; float hs(float n){ return fract(sin(n)*43758.5453); }').replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>\n float bk=texture2D(uBl,vEmissiveMapUv).r; if(bk>.02){ float id=floor(bk*255.+.5); float st=floor(uT*(2.2+4.*hs(id))+id*.37); totalEmissiveRadiance*=mix(.10,1.,step(.36,hs(st*1.37+id))); }${extra}`); }; mat.customProgramCacheKey = () => 'blink' + extra.length; return mat; };

export default class DataCenter {
  static async create(d, api) {
    const s = new DataCenter(); s.d = d; s.api = api; const sc = s.scene = new THREE.Scene(); const cold = new THREE.Color(d.tint || '#0a1220'); sc.background = cold.clone().multiplyScalar(.42); sc.fog = new THREE.FogExp2(new THREE.Color('#0b1524'), .075);
    const env = await api.env('warehouse'); sc.environment = env.map; sc.environmentIntensity = d.ambient ?? .62; s.T = { value: 0 }; s.N = d.length || 15; const F = faces(), r = rng(3); const world = new THREE.Group();
    const frame = new THREE.MeshStandardMaterial({ color: 0x0f1115, metalness: .85, roughness: .42, roughnessMap: grainTex() }); const steel = new THREE.MeshStandardMaterial({ color: 0x565d69, metalness: .95, roughness: .35 });
    const fm = F.map(f => { const m = new THREE.MeshStandardMaterial({ map: f.map, emissiveMap: f.em, emissive: 0xffffff, emissiveIntensity: 3.1, metalness: .55, roughness: .46, bumpMap: f.map, bumpScale: 1.6 }); m.userData.bl = f.bl; return BLINK(m, s.T); });
    const post = new RoundedBoxGeometry(.05, HT, .05, 2, .008), cap = new RoundedBoxGeometry(1.02, .07, PITCH - .02, 2, .012), body = new THREE.BoxGeometry(1.0, HT - .06, PITCH - .03), fp = new THREE.PlaneGeometry(.54, HT - .14);
    const n = s.N * 2, iB = new THREE.InstancedMesh(body, new THREE.MeshStandardMaterial({ color: 0x0a0b0e, metalness: .6, roughness: .6 }), n), iP = new THREE.InstancedMesh(post, frame, n * 2), iC = new THREE.InstancedMesh(cap, frame, n * 2), M = new THREE.Matrix4(); let i = 0, j = 0, k = 0; s.racks = {}; s.slots = [];
    for (const side of [-1, 1]) for (let q = 0; q < s.N; q++) {
      const z = -q * PITCH; M.makeTranslation(side * (FX + .53), HT / 2, z); iB.setMatrixAt(i++, M); for (const e of [-1, 1]) { M.makeTranslation(side * FX, HT / 2, z + e * (PITCH / 2 - .032)); iP.setMatrixAt(j++, M); } M.makeTranslation(side * (FX + .5), HT + .01, z); iC.setMatrixAt(k++, M); M.makeTranslation(side * (FX + .5), .035, z); iC.setMatrixAt(k++, M);
      const f = new THREE.Mesh(fp, fm[Math.floor(r() * 4)]); f.position.set(side * (FX + .016), HT / 2, z); f.rotation.y = -side * Math.PI / 2; f.receiveShadow = true; world.add(f); s.slots.push({ side, q, z });
    }
    iB.castShadow = iP.castShadow = true; world.add(iB, iP, iC);
    // cable trays, cables, ceiling lights
    const len = s.N * PITCH + 3, zc = -s.N * PITCH / 2 + 1, tray = new THREE.MeshStandardMaterial({ color: 0x6b7280, metalness: .9, roughness: .45 });
    for (const x of [-.62, .62]) { for (const e of [-.15, .15]) { const b = new THREE.Mesh(new THREE.BoxGeometry(.02, .07, len), tray); b.position.set(x + e, 2.46, zc); world.add(b); } const rung = new THREE.InstancedMesh(new THREE.BoxGeometry(.3, .014, .02), tray, 60); for (let a = 0; a < 60; a++) { M.makeTranslation(x, 2.43, 1.6 - a * .22); rung.setMatrixAt(a, M); } world.add(rung);
      const cols = x < 0 ? ['#1c4fae', '#1c4fae', '#17408c', '#2563c9'] : ['#c99a1c', '#b98712', '#d8a927', '#8a8f98']; for (let a = 0; a < 16; a++) { const pts = [], ox = x + (r() - .5) * .24, oy = 2.455 + r() * .055; for (let z = 2; z > -len; z -= .9) pts.push(V(ox + (r() - .5) * .03, oy + (r() - .5) * .014, z)); const m = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 70, .0095 + r() * .004, 6), new THREE.MeshStandardMaterial({ color: cols[a % 4], roughness: .5 })); world.add(m); } }
    const strip = new THREE.MeshBasicMaterial({ color: new THREE.Color(5.2, 6.1, 7.2) }), si = new THREE.InstancedMesh(new THREE.BoxGeometry(.10, .025, 1.15), strip, 9); for (let a = 0; a < 9; a++) { M.makeTranslation(0, 2.86, 1 - a * 1.6); si.setMatrixAt(a, M); } world.add(si);
    const ceil = new THREE.Mesh(new THREE.PlaneGeometry(5, len + 4), new THREE.MeshStandardMaterial({ color: 0x0c0e13, roughness: .9 })); ceil.rotation.x = Math.PI / 2; ceil.position.set(0, 2.9, zc); world.add(ceil);
    const end = new THREE.Mesh(new THREE.PlaneGeometry(4, 3), new THREE.MeshStandardMaterial({ color: 0x0a0d13, roughness: .7 })); end.position.set(0, 1.5, -s.N * PITCH - .1); world.add(end); sc.add(world);
    // mirror world under a semi-clear polished floor gives real reflections at almost no cost
    const mir = world.clone(true); mir.scale.y = -1; mir.traverse(o => { o.castShadow = false; }); sc.add(mir);
    const [fc, fg] = canvas(1024, 1024); fg.fillStyle = '#2a2f38'; fg.fillRect(0, 0, 1024, 1024); const fr = rng(8); for (let a = 0; a < 5200; a++) { const v = 34 + fr() * 26; fg.fillStyle = `rgba(${v},${v + 3},${v + 9},.5)`; fg.fillRect(fr() * 1024, fr() * 1024, 2 + fr() * 3, 2 + fr() * 3); } fg.strokeStyle = '#090b0e'; fg.lineWidth = 7; fg.strokeRect(0, 0, 1024, 1024); fg.strokeStyle = '#4a515d'; fg.lineWidth = 2; fg.strokeRect(7, 7, 1010, 1010); const ft = tex(fc); ft.wrapS = ft.wrapT = THREE.RepeatWrapping; ft.repeat.set(5 / .6, (len + 6) / .6); ft.anisotropy = 12;
    const fmat = new THREE.MeshStandardMaterial({ map: ft, metalness: .25, roughness: .34, transparent: true }); fmat.onBeforeCompile = q => { q.fragmentShader = q.fragmentShader.replace('#include <opaque_fragment>', 'float fz=pow(1.-max(dot(normalize(vViewPosition),normal),0.),3.); diffuseColor.a=mix(.93,.52,fz);\n#include <opaque_fragment>'); }; const floor = new THREE.Mesh(new THREE.PlaneGeometry(5, len + 6), fmat); floor.rotation.x = -Math.PI / 2; floor.position.z = zc; floor.receiveShadow = true; sc.add(floor);
    // light
    for (let a = 0; a < 3; a++) { const l = new THREE.SpotLight(0xdbe8ff, 44, 8, 1.25, .95, 1.6); l.position.set(0, 2.8, .4 - a * 3.4); l.target.position.set(0, 0, .2 - a * 3.4); if (a === 0) { l.castShadow = true; l.shadow.mapSize.set(1024, 1024); l.shadow.bias = -.0006; l.shadow.radius = 5; } sc.add(l, l.target); } sc.add(new THREE.HemisphereLight(0x9fbbe8, 0x1a2130, .85)); for (const [x, z, k] of [[-.5, -1.2, 5], [.5, -4.2, 5], [0, -7.4, 6]]) { const q = new THREE.PointLight(0xbfd8ff, k, 5, 1.6); q.position.set(x, 1.9, z); sc.add(q); }
    // named racks: light bar and glow, switched on by act "light"
    (d.racks || []).forEach((R, a) => { const side = R.side === 'l' ? -1 : 1, z = -(R.slot ?? 3 + a * 3) * PITCH, col = new THREE.Color(R.color || api.accent), bars = []; for (const e of [-1, 1]) { const m = new THREE.Mesh(new THREE.BoxGeometry(.009, HT - .1, .009), new THREE.MeshBasicMaterial({ color: 0 })); m.position.set(side * (FX - .031), HT / 2, z + e * (PITCH / 2 - .03)); sc.add(m); bars.push(m); const m2 = m.clone(); m2.position.y *= -1; sc.add(m2); bars.push(m2); }
      const pl = new THREE.PointLight(col, 0, 2.6, 1.6); pl.position.set(side * (FX - .42), 1.25, z); sc.add(pl); const plate = s.plate(R.label || R.id, col); plate.position.set(side * (FX - .036), HT + .012, z); plate.rotation.y = -side * Math.PI / 2; sc.add(plate); s.racks[R.id] = { ...R, side, z, col, bars, pl, plate, on: api.when('light', R.id) }; });
    s.packets = api.acts.filter(a => a.act === 'packet').map(a => s.addPacket(a)); return s;
  }
  plate(txt, col) { const [c, g] = canvas(1024, 128); g.fillStyle = '#05070c'; rr(g, 0, 0, 1024, 128, 20); g.fill(); g.font = '700 74px Inter'; g.fillStyle = '#eaf2ff'; g.textAlign = 'center'; g.textBaseline = 'middle'; let s = 74; while (g.measureText(txt).width > 940 && s > 24) { s -= 2; g.font = `700 ${s}px Inter`; } g.fillText(txt, 512, 68); const t = tex(c); return new THREE.Mesh(new THREE.PlaneGeometry(.56, .07), new THREE.MeshBasicMaterial({ map: t, color: new THREE.Color(.5, .5, .5) })); }
  addPacket(a) {      // a message that leaves one rack, runs along the cable tray and enters another
    const A = this.racks[a.from], B = this.racks[a.to], col = new THREE.Color(a.color || (a.kind === 'answer' ? '#4dffa6' : '#6db8ff')), p = [V(A.side * (FX - .05), 1.35, A.z), V(A.side * (FX - .10), 2.05, A.z), V(A.side * .60, 2.36, lerp(A.z, B.z, .10)), V(lerp(A.side, B.side, .5) * .58, 2.38, lerp(A.z, B.z, .5)), V(B.side * .60, 2.36, lerp(A.z, B.z, .90)), V(B.side * (FX - .10), 2.05, B.z), V(B.side * (FX - .05), 1.35, B.z)];
    const cu = new THREE.CatmullRomCurve3(p, false, 'centripetal'), u = { h: { value: 0 }, c: { value: col }, f: { value: 1 } }; const m = new THREE.Mesh(new THREE.TubeGeometry(cu, 160, .011, 8), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: u, vertexShader: 'varying float x; void main(){ x=uv.x; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }', fragmentShader: 'uniform float h,f; uniform vec3 c; varying float x; void main(){ float d=h-x; if(d<0.) discard; float a=exp(-d*7.); gl_FragColor=vec4((c*(a*3.4+.16)+vec3(1.)*smoothstep(.03,0.,d)*4.)*f,1.); }' })); this.scene.add(m);
    const l = new THREE.PointLight(col, 0, 2.4, 1.5); this.scene.add(l); return { a, cu, u, m, l };
  }
  shot(s) {
    s = typeof s === 'string' ? { on: s } : (s || {});
    if (s.on && this.racks[s.on]) { const R = this.racks[s.on], a = (s.angle ?? 38) * Math.PI / 180, D = s.dist ?? 2.15, look = V(R.side * (FX - .02), s.y ?? 1.42, R.z - .04); const p = V(R.side * FX - R.side * Math.cos(a) * Math.min(D, 1.72), s.h ?? 1.56, R.z + Math.sin(a) * D); return pose(p, look, s.fov ?? 40, { shift: s.shift ?? [0, 0], dolly: s.dolly ?? .10, az: s.az ?? -.05 * R.side, move: s.move ?? 2.4, cut: s.cut, aperture: s.aperture ?? 1.5 }); }
    const z = s.z ?? 1.6; return pose(V(s.x ?? .05, s.h ?? 1.5, z), V(s.lx ?? 0, s.y ?? 1.36, z - 4), s.fov ?? 46, { shift: s.shift ?? [0, 0], dolly: 0, az: 0, track: [0, 0, -(s.walk ?? 1.3)], move: s.move ?? 2.4, cut: s.cut, focus: s.focus ?? 4, aperture: s.aperture ?? .9 });
  }
  anchor(id) { const R = this.racks[id]; return R ? V(R.side * (FX - .04), 1.72, R.z) : null; }
  update(t) {
    this.T.value = t; for (const k in this.racks) { const R = this.racks[k], o = R.on === undefined ? 0 : prog(t, R.on, .9, smooth); R.bars.forEach(b => b.material.color.copy(R.col).multiplyScalar(2.7 * o + .02)); R.pl.intensity = 3.4 * o; R.plate.material.color.setScalar(.35 + 1.5 * o); }
    for (const p of this.packets) { const d = p.a.dur || 1.6, k = prog(t, p.a.t, d, smooth), f = 1 - prog(t, p.a.t + d + .15, .7); p.u.h.value = k; p.u.f.value = f; p.m.visible = k > 0 && f > 0; p.l.intensity = k > 0 && k < 1 ? 5 * Math.min(1, k * 8, (1 - k) * 8) : 0; if (p.l.intensity > 0) p.l.position.copy(p.cu.getPointAt(k)); }
  }
  look() { return { bloom: .62, threshold: 1.0, exposure: this.d.exposure ?? 1.25, vignette: .55, sat: 1.04, contrast: 1.06, grain: .024 }; }
}
