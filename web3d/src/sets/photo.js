// A real photograph with real depth: the camera moves INTO the picture and the focus can travel from near to far. Falls back to a flat picture when no depth map exists.
import * as THREE from 'three';
import { V, prog, smooth, lerp, clamp01 } from '../util.js';
import { pose } from '../cam.js';
import { images } from './desk.js';

export default class Photo {
  static async create(d, api) {
    const s = new Photo(); s.d = d; s.api = api; const sc = s.scene = new THREE.Scene(); sc.background = new THREE.Color(0x020306); api.img = await images(api, d); const im = api.img[d.image], A = api.assets.photos[d.image]; if (!im) throw new Error('photo missing: ' + d.image);
    const tx = new THREE.Texture(im); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 12; tx.needsUpdate = true; const asp = im.width / im.height; s.H = 10; s.W = s.H * asp; s.rel = 0; let geo;
    if (A.depth && d.depth !== false) {
      const di = await new Promise((ok, no) => { const q = new Image(); q.onload = () => ok(q); q.onerror = no; q.src = A.depth; }); const gw = 420, gh = Math.max(40, Math.round(gw / asp)), c = document.createElement('canvas'); c.width = gw + 1; c.height = gh + 1; const g = c.getContext('2d', { willReadFrequently: true }); g.filter = 'blur(1.1px)'; g.drawImage(di, 0, 0, gw + 1, gh + 1); const px = g.getImageData(0, 0, gw + 1, gh + 1).data; geo = new THREE.PlaneGeometry(1, 1, gw, gh); s.rel = (d.relief ?? 1) * 3.4; s.dep = (u, v) => px[(Math.round(clamp01(v) * gh) * (gw + 1) + Math.round(clamp01(u) * gw)) * 4] / 255;
      // near things come forward and are scaled so the picture looks untouched from the start position
      const D0 = s.D0 = s.H / 2 / Math.tan(17 * Math.PI / 180), p = geo.attributes.position; for (let i = 0; i < p.count; i++) { const u = p.getX(i) + .5, v = .5 - p.getY(i), z = (s.dep(u, v) - .5) * s.rel, k = (D0 - z) / D0; p.setXYZ(i, (u - .5) * s.W * k, (.5 - v) * s.H * k, z); }
    } else { s.D0 = s.H / 2 / Math.tan(17 * Math.PI / 180); s.dep = () => .5; geo = new THREE.PlaneGeometry(s.W, s.H); }
    s.mesh = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map: tx })); sc.add(s.mesh); s.asp = asp; return s;
  }
  at(u, v) { const z = this.rel ? (this.dep(u, v) - .5) * this.rel : 0, k = (this.D0 - z) / this.D0; return V((u - .5) * this.W * k, (.5 - v) * this.H * k, z); }
  anchor(id) { if (Array.isArray(id)) return this.at(id[0], id[1]); const p = (this.d.spots || {})[id]; return p ? this.at(p[0], p[1]) : this.at(.5, .5); }
  shot(s) {      // u,v = point of interest in the picture (0..1), zoom 1 = whole picture fills the frame, slide = sideways travel, push = forward travel
    s = typeof s === 'string' ? {} : (s || {}); const cover = Math.max(1, (16 / 9) / this.asp), z = Math.max(1.10, s.zoom ?? 1.12) * cover, D = this.D0 / z, hw = this.H / z * (16 / 9) / 2, hh = this.H / z / 2; const lim = (x, a, b) => Math.max(-Math.max(0, a - b), Math.min(Math.max(0, a - b), x)); const sl = s.slide ?? .5, m = .985; let cx = lim(((s.u ?? .5) - .5) * this.W, this.W / 2 * m, hw + Math.abs(sl) / 2), cy = lim((.5 - (s.v ?? .5)) * this.H, this.H / 2 * m, hh);
    const look = V(cx - sl / 2, cy, 0); return pose(V(cx - sl / 2 - sl * (s.parallax ?? .55), cy, D), look, 34, { dolly: s.push ?? .055, az: 0, track: [sl, 0, 0], move: s.move ?? 2.6, cut: s.cut, focus: s.near !== undefined ? D - (s.near - .5) * this.rel : undefined, aperture: this.rel ? (s.aperture ?? .0) : 0, shift: s.shift ?? [0, 0] });
  }
  update() { }
  look() { return { bloom: .18, threshold: 1.1, exposure: this.d.exposure ?? 1, vignette: .5, sat: this.d.sat ?? 1.02, contrast: 1.03, grain: .014, flat: 1 }; }
}
