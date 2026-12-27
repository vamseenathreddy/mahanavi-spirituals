// Reddy Linux 3D engine. window.setup(spec) prepares the video; await window.frame(t) draws second t. Every frame depends only on t, so frames can be made in any order.
import * as THREE from 'three';
import { EXRLoader } from 'three/examples/jsm/loaders/EXRLoader.js';
import { W, H, V, prog, smooth, clamp01, css, setSize } from './util.js';
import { Post } from './post.js';
import { Rig } from './cam.js';
import { Overlay } from './overlay.js';
import Earth from './sets/earth.js';
import DataCenter from './sets/datacenter.js';
import Desk from './sets/desk.js';
import Photo from './sets/photo.js';
import Keys from './sets/keys.js';
import Chip from './sets/chip.js';
import Layers from './sets/layers.js';
import Compare from './sets/compare.js';
import Cards from './sets/cards.js';

const SETS = { earth: Earth, datacenter: DataCenter, desk: Desk, photo: Photo, keys: Keys, chip: Chip, layers: Layers, compare: Compare, cards: Cards };
let R, POST, SPEC, OV, PR = 1; const LIVE = new Map(), ENV = new Map();

async function env(name) {
  if (ENV.has(name)) return ENV.get(name);
  const p = new EXRLoader().loadAsync(`assets/hdri/${name}.exr`).then(t => { t.mapping = THREE.EquirectangularReflectionMapping; const g = new THREE.PMREMGenerator(R), rt = g.fromEquirectangular(t); g.dispose(); rt.texture.__keep = 1; return { map: rt.texture, sky: t }; });
  ENV.set(name, p); return p;
}
async function live(i) {
  if (LIVE.has(i)) return LIVE.get(i);
  const sc = SPEC.scenes[i], C = SETS[sc.set]; if (!C) throw new Error('unknown set ' + sc.set);
  const api = { env, acts: sc.acts, beats: sc.beats, T0: sc.start, T1: sc.end, accent: new THREE.Color(SPEC.accentCss), warm: new THREE.Color(SPEC.warmCss), data: SPEC.data || {}, assets: SPEC.assets || {}, pr: PR, renderer: R, when: (act, on) => { const a = sc.acts.find(a => a.act === act && (on === undefined || a.on === on)); return a ? a.t : undefined; } };
  const s = await C.create(sc.data || {}, api); s.cam = new THREE.PerspectiveCamera(34, W / H, s.near || .05, s.far || 400);
  const keys = []; sc.beats.forEach((b, k) => { const end = k + 1 < sc.beats.length ? sc.beats[k + 1].start : sc.end + .4, S0 = b.shot, p = s.shot(S0, b, k, sc.beats.length); let t = b.start; if (S0 && S0.from) { const h = S0.hold ?? 1.6; const f = s.shot(typeof S0.from === 'string' ? { view: S0.from } : S0.from, b, k, sc.beats.length); f.dolly *= .6; f.az *= .5; keys.push({ t, end: t + h, pose: f }); t += h; } keys.push({ t, end, pose: p }); }); s.rig = new Rig(keys);
  LIVE.set(i, s); for (const k of [...LIVE.keys()]) if (LIVE.size > 3 && k < i - 1) LIVE.delete(k); return s;
}
function shoot(s, t, slot, extra) {
  const p = s.rig.at(t); const c = s.cam; c.position.copy(p.pos); c.up.set(0, 1, 0); c.lookAt(p.look); c.fov = p.fov;
  const sy = p.shift[1] + (H > W ? s.lift3 ?? s.d?.lift ?? .07 : 0); if (p.shift[0] || sy) c.setViewOffset(W, H, -p.shift[0] * W, sy * H, W, H); else c.clearViewOffset(); c.updateProjectionMatrix(); c.updateMatrixWorld();
  s.update(t, c); const l = { ...s.look(t), ...(s.d && s.d.look) }; l.focus = p.focus ?? l.focus ?? c.position.distanceTo(p.look); l.aperture = p.aperture ?? l.aperture ?? 0; l.dim = Math.max(l.dim || 0, extra.dim || 0); if (s.d && s.d.dofOff) l.aperture = 0;
  POST.draw(s.scene, c, l, slot, (t * 61.7) % 97); return c;
}
const pv = new THREE.Vector3();
function projector(s, c) { return id => { const w = s.anchor && s.anchor(id); if (!w) return null; pv.copy(w).project(c); return { x: (pv.x * .5 + .5) * W, y: (-.5 * pv.y + .5) * H, ok: pv.z < 1 && (!s.visible || s.visible(id, c)) }; }; }

window.setup = async (spec) => {
  SPEC = spec; PR = window.devicePixelRatio || 1; if (spec.portrait) { setSize(1080, 1920); document.documentElement.classList.add('portrait'); } await Promise.all(['400 20px Inter', '500 20px Inter', '600 20px Inter', '700 20px Inter', '800 20px Inter', '600 20px Figtree', '700 20px Figtree', '800 20px Figtree', '400 20px "JetBrains Mono"', '700 20px "JetBrains Mono"'].map(f => document.fonts.load(f)));
  R = new THREE.WebGLRenderer({ canvas: document.getElementById('c'), antialias: false, powerPreference: 'high-performance' }); R.setPixelRatio(1); const w = Math.round(W * PR), h = Math.round(H * PR); R.setSize(w, h, false);
  R.toneMapping = THREE.NoToneMapping; R.outputColorSpace = THREE.LinearSRGBColorSpace; R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.info.autoReset = true;
  POST = new Post(R, w, h); OV = new Overlay(spec); return true;
};
const FADE = .7;
window.frame = async (t, opt = {}) => {
  const S = SPEC.scenes; let i = 0; while (i + 1 < S.length && t >= S[i + 1].start) i++;
  const cur = S[i], cut = k => (S[k] && S[k].enter === 'cut'); let a = i, b = -1, k = 0;
  if (i + 1 < S.length && !cut(i + 1) && t > S[i + 1].start - FADE / 2) { b = i + 1; k = smooth((t - (S[i + 1].start - FADE / 2)) / FADE); }
  else if (i > 0 && !cut(i) && t < cur.start + FADE / 2) { a = i - 1; b = i; k = smooth((t - (cur.start - FADE / 2)) / FADE); }
  const s = await live(a), main = i === a ? s : await live(b); const other = b >= 0 ? await live(b) : null;
  const dimAt = (sc) => { let d = 0; for (const q of sc.acts) if (q.act === 'aha' || q.act === 'quiz') d = Math.max(d, (q.act === 'quiz' ? .72 : .30) * Math.min(prog(t, q.t - .2, .9), 1 - prog(t, (q.until ?? q.end) - .5, .6))); return d; };
  const c1 = shoot(s, t, 0, { dim: dimAt(S[a]) }); let c = c1; if (other) { const c2 = shoot(other, t, 1, { dim: dimAt(S[b]) }); if (main === other) c = c2; }
  POST.present(other ? k : 0); const fin = SPEC.portrait ? 0 : prog(t, SPEC.total - 1.0, .9), fi = SPEC.portrait ? 0 : 1 - prog(t, 0, .8);      // a Short starts on picture and ends with a hard cut
  document.getElementById('c').style.opacity = (1 - Math.max(fin, fi)).toFixed(3); document.getElementById('ui').style.opacity = (1 - fin).toFixed(3);
  if (!opt.clean) OV.draw(t, { si: i, anchor: projector(main, c), credit: cur.credit, scrim: main.scrim }); document.getElementById('ui').style.display = opt.clean ? 'none' : '';
  const gl = R.getContext(), px = new Uint8Array(4); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); return true;
};
// thumbnail: a clean frame of one scene (own camera pose allowed) with very large words
window.thumb = async () => {
  const T = SPEC.thumb, i = (T.scene || 1) - 1, sc = SPEC.scenes[i], b = sc.beats[(T.beat || 1) - 1], t = T.beat ? b.start + (b.end - b.start) * (T.at ?? .8) : sc.start + (sc.end - sc.start) * (T.at ?? .8); const s = await live(i);
  if (T.shot) { const keep = s.rig; s.rig = new Rig([{ t: t - 1, end: t + 1, pose: s.shot({ ...T.shot, dolly: 0, az: 0 }) }]); shoot(s, t, 0, {}); s.rig = keep; } else shoot(s, t, 0, {});
  POST.present(0); document.getElementById('c').style.opacity = 1; const u = document.getElementById('ui'); u.style.display = ''; u.style.opacity = 1; [...u.children].forEach(e => { e.style.display = 'none'; });
  // every line is stretched to the same width, so short words and numbers become huge
  const e = document.createElement('div'); e.className = 'thumb ' + (T.side || 'left'); e.innerHTML = `<div class="g"></div><div class="x">${T.text.map(x => `<div><span>${x.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/\*\*(.+?)\*\*/g, '<b>$1</b>')}</span></div>`).join('')}</div>`; e.style.position = 'absolute'; u.appendChild(e);
  const rows = [...e.querySelectorAll('span')], want = T.width || 900; let tot = 0; const fs = rows.map(r => { r.style.fontSize = '100px'; const f = Math.min(T.max || 560, 100 * want / r.offsetWidth); tot += f * .92; return f; }), k = Math.min(1, 900 / tot); rows.forEach((r, i) => { r.style.fontSize = Math.round(fs[i] * k) + 'px'; }); return true;
};
// camera position, target and screen place of the scene's subject at second t (used by the test that nothing sways)
window.path = async ts => { const S = SPEC.scenes, out = []; for (const t of ts) { let i = 0; while (i + 1 < S.length && t >= S[i + 1].start) i++; const s = await live(i), p = s.rig.at(t); out.push([i, ...p.pos.toArray(), ...p.look.toArray(), p.fov]); } return out; };
window.ENGINE = 2;
