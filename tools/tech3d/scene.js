// 3D scenes for the narrated tech Short. The page draws ONE transparent frame on demand: window.setState(sceneIndex, seconds).
// Headline, captions, legends and the subscribe reminder are drawn over it by Python (PIL).
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

const W = 880, H = 1040;
const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.setSize(W, H);
renderer.setPixelRatio(1);
renderer.setClearColor(0x000000, 0);
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
document.body.appendChild(renderer.domElement);

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(30, W / H, 0.1, 100);
camera.setViewOffset(W, H, 0, -45, W, H);
scene.add(new THREE.HemisphereLight(0xb6ccff, 0x0a0e1c, 0.75));
const sun = new THREE.DirectionalLight(0xffffff, 1.9);
sun.position.set(5, 9, 7);
sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048);
Object.assign(sun.shadow.camera, { left: -9, right: 9, top: 9, bottom: -9, near: 1, far: 30 });
sun.shadow.bias = -0.0004;
sun.shadow.radius = 4;
scene.add(sun);
const rim = new THREE.PointLight(0x4aa8ff, 40, 30);
rim.position.set(-6, 4, -5);
scene.add(rim);

const floor = new THREE.Mesh(new THREE.PlaneGeometry(60, 60), new THREE.ShadowMaterial({ opacity: 0.5 }));
floor.rotation.x = -Math.PI / 2;
floor.receiveShadow = true;
scene.add(floor);

const _glow = {};
function glowTex(rgb) {
  if (_glow[rgb]) return _glow[rgb];
  const c = document.createElement('canvas'); c.width = c.height = 256;
  const g = c.getContext('2d'); const r = g.createRadialGradient(128, 128, 4, 128, 128, 126);
  r.addColorStop(0, `rgba(${rgb},0.55)`); r.addColorStop(0.5, `rgba(${rgb},0.16)`); r.addColorStop(1, `rgba(${rgb},0)`);
  g.fillStyle = r; g.fillRect(0, 0, 256, 256);
  return (_glow[rgb] = new THREE.CanvasTexture(c));
}
const glow = new THREE.Mesh(new THREE.PlaneGeometry(9, 9), new THREE.MeshBasicMaterial({ map: glowTex('60,150,255'), transparent: true, depthWrite: false }));
glow.rotation.x = -Math.PI / 2; glow.position.y = 0.01;
scene.add(glow);

const ease = (u) => { u = Math.max(0, Math.min(1, u)); return 0.5 - 0.5 * Math.cos(Math.PI * u); };
const back = (u) => { u = Math.max(0, Math.min(1, u)); const c = 1.7; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2; };
const col = (a) => new THREE.Color().setRGB(a[0] / 255, a[1] / 255, a[2] / 255, THREE.SRGBColorSpace);

function labelTexture(text, fg = '#fff', px = 64, w = 768, h = 128) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const g = c.getContext('2d'); g.font = `${px}px PoppinsB, sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle';
  let size = px; while (g.measureText(text).width > w - 40 && size > 20) { size -= 4; g.font = `${size}px PoppinsB, sans-serif`; }
  g.lineWidth = 8; g.strokeStyle = 'rgba(0,0,0,0.55)'; g.strokeText(text, w / 2, h / 2 + 4);
  g.fillStyle = fg; g.fillText(text, w / 2, h / 2 + 4);
  const t = new THREE.CanvasTexture(c); t.anisotropy = 4; return t;
}
function label(text, width, fg = '#ffffff', px = 64) {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(width, width / 6), new THREE.MeshBasicMaterial({ map: labelTexture(text, fg, px), transparent: true, depthWrite: false }));
  m.renderOrder = 5; return m;
}
function block(w, h, d, color, text, fg = '#fff', emissive = 0) {
  const g = new THREE.Group();
  const mat = new THREE.MeshStandardMaterial({ color: col(color), roughness: 0.32, metalness: 0.12, transparent: true, emissive: col(color), emissiveIntensity: emissive });
  const m = new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 4, Math.min(0.09, h * 0.3)), mat);
  m.castShadow = true; m.receiveShadow = true; g.add(m);
  if (text) { const l = label(text, Math.min(w * 0.92, h * 6.2)); l.position.set(0, 0, d / 2 + 0.012); g.add(l); }
  g.userData.mat = mat; g.userData.h = h; return g;
}
function fadeAll(g, a) { g.traverse((o) => { if (o.material) { const ms = Array.isArray(o.material) ? o.material : [o.material]; ms.forEach((m) => { m.opacity = a; }); } }); }

function cam(target, dist, az, polar) {
  camera.position.set(target[0] + dist * Math.sin(polar) * Math.sin(az), target[1] + dist * Math.cos(polar), target[2] + dist * Math.sin(polar) * Math.cos(az));
  camera.lookAt(target[0], target[1], target[2]);
}

// Presentation-style camera: a smooth path through keyframes (target, distance, azimuth, polar) over the scene's length, p = 0..1.
function hermite(vals, ps, p) {
  const n = vals.length; let i = 0;
  while (i < n - 2 && p > ps[i + 1]) i++;
  const m = (k) => (k <= 0 || k >= n - 1) ? 0 : (vals[k + 1] - vals[k - 1]) / (ps[k + 1] - ps[k - 1]);
  const h = ps[i + 1] - ps[i], t = Math.max(0, Math.min(1, (p - ps[i]) / h)), t2 = t * t, t3 = t2 * t;
  return (2 * t3 - 3 * t2 + 1) * vals[i] + (t3 - 2 * t2 + t) * h * m(i) + (-2 * t3 + 3 * t2) * vals[i + 1] + (t3 - t2) * h * m(i + 1);
}
function path(p, keys, u) {
  p = Math.max(0, Math.min(1, p));
  const ps = keys.map((k) => k.p), f = (g) => hermite(keys.map(g), ps, p);
  cam([f((k) => k.t[0]), f((k) => k.t[1]), f((k) => k.t[2])], f((k) => k.d), f((k) => k.az) + 0.03 * Math.sin(u * 0.8), f((k) => k.pol));
}

const SC = [];

// ---------- title: heavy VM tower against a light container cluster
function buildTitle(sc) {
  const g = new THREE.Group();
  const L = new THREE.Group(), R = new THREE.Group();
  for (let i = 0; i < 3; i++) { const b = block(2.5, 1.0, 2.2, [255, 140, 90], i === 2 ? '' : '', '#fff'); b.position.y = 0.55 + i * 1.12; L.add(b); }
  for (let y = 0; y < 3; y++) for (let x = 0; x < 3; x++) for (let z = 0; z < 2; z++) { const b = block(0.62, 0.62, 0.62, [70, 220, 150]); b.position.set((x - 1) * 0.78, 0.36 + y * 0.78, (z - 0.5) * 0.8); R.add(b); }
  L.position.x = -2.1; R.position.x = 2.1; g.add(L, R);
  const l1 = label(sc.left, 3.2, '#ff8c5a'); l1.position.set(-2.1, -0.55, 1.9); l1.rotation.x = -0.5; g.add(l1);
  const l2 = label(sc.right, 3.2, '#46dc96'); l2.position.set(2.1, -0.55, 1.9); l2.rotation.x = -0.5; g.add(l2);
  const vs = new THREE.Mesh(new THREE.SphereGeometry(0.8, 48, 32), new THREE.MeshStandardMaterial({ color: col([60, 190, 255]), roughness: 0.2, emissive: col([30, 120, 200]), emissiveIntensity: 0.6 }));
  vs.position.set(0, 1.9, 0.6); vs.castShadow = true; g.add(vs);
  const vl = label('VS', 2.4, '#06101c'); vl.position.set(0, 1.9, 1.64); g.add(vl);
  return { group: g, update(u, p) {
    L.children.forEach((b, i) => { const k = back(u * 1.5 - i * 0.18); b.position.y = (0.55 + i * 1.12) + (1 - Math.min(1, k)) * 5; fadeAll(b, Math.min(1, k * 1.6)); });
    R.children.forEach((b, i) => { const k = back(u * 1.6 - 0.35 - i * 0.025); b.scale.setScalar(Math.max(0.001, Math.min(1.1, k))); });
    L.rotation.y = Math.sin(u * 0.8) * 0.25; R.rotation.y = -Math.sin(u * 0.8) * 0.25;
    const k = back(u * 1.4 - 0.6); vs.scale.setScalar(Math.max(0.001, k) * (1 + 0.04 * Math.sin(u * 7))); vl.scale.setScalar(Math.max(0.001, k));
    path(p, [{ p: 0, t: [-2.1, 1.5, 0], d: 11.5, az: 0.5, pol: 1.25 }, { p: 0.5, t: [0, 1.7, 0], d: 17.5, az: 0, pol: 1.15 }, { p: 1, t: [2.1, 1.4, 0], d: 12, az: -0.5, pol: 1.2 }], u);
  } };
}

// ---------- stack: layers drop in one by one
function buildStack(sc) {
  const g = new THREE.Group();
  const K = 1 / 118, WD = 5.4, DP = 2.7, GAP = 0.09;
  let y = 0; const items = [];
  sc.layers.forEach((Ly, i) => {
    const h = Ly.h * K, c = Ly.color;
    const it = { group: new THREE.Group(), y: 0, i, hl: sc.highlight === i, blocks: [] };
    if (Ly.cells) {
      const n = Ly.cells, gap = 0.18, cw = (WD - gap * (n - 1)) / n, sh = Ly.sub_h * K;
      for (let k = 0; k < n; k++) {
        const x = -WD / 2 + cw / 2 + k * (cw + gap);
        const b = block(cw, h, DP * 0.86, c, Ly.label, '#fff'); b.position.set(x, y + h / 2, 0); it.group.add(b); it.blocks.push(b);
        const a = block(cw * 0.78, sh, DP * 0.7, [Math.min(255, c[0] + 30), Math.min(255, c[1] + 30), Math.min(255, c[2] + 30)], Ly.sub, '#06101c', 0.18);
        a.position.set(x, y + h + GAP + sh / 2, 0); it.group.add(a); it.blocks.push(a);
      }
      it.top = y + h + GAP + sh; y = it.top + GAP;
    } else {
      const b = block(WD, h, DP, c, Ly.label, '#fff', it.hl ? 0.2 : 0); b.position.y = y + h / 2; it.group.add(b); it.blocks.push(b); it.main = b;
      y += h + GAP;
    }
    items.push(it); g.add(it.group);
  });
  const total = y;
  return { group: g, update(u, p) {
    items.forEach((it) => {
      const k = back((u - 0.3 - it.i * 0.62) / 0.75);
      it.group.position.y = (1 - Math.min(1, k)) * 6; fadeAll(it.group, Math.max(0, Math.min(1, k * 1.5)));
      if (it.hl && it.main) { it.main.userData.mat.emissiveIntensity = 0.35 + 0.35 * Math.sin(u * 6); it.main.scale.set(1 + 0.012 * Math.sin(u * 6), 1, 1); }
    });
    path(p, [{ p: 0, t: [0, 0.5, 0], d: 11, az: 0.55, pol: 1.45 }, { p: 0.45, t: [0, total * 0.55, 0], d: 14, az: 0.15, pol: 1.28 }, { p: 1, t: [0, total / 2, 0], d: 16.2, az: -0.35, pol: 1.1 }], u);
  } };
}

// ---------- bars: horizontal bars growing toward the camera's right, rows receding
function buildBars(sc) {
  const g = new THREE.Group();
  const rows = sc.rows, both = sc.show.includes('ct'), LEN = 4.0;
  const rowsG = rows.map((r, i) => {
    const rg = new THREE.Group();
    const z = -i * (both ? 2.6 : 2.2);
    const nm = label(r.label, 3.4, '#ffffff'); nm.position.set(-1.9, 1.05, z - 0.45); rg.add(nm);
    const vm = block(1, 0.62, 0.7, [255, 140, 90]); vm.position.set(0, 0.36, z); rg.add(vm);
    const vt = label(r.vm_text, 2.6, '#ffb48c'); rg.add(vt);
    let ct = null, ctt = null;
    if (both) { ct = block(1, 0.62, 0.7, [70, 220, 150]); ct.position.set(0, 0.36, z + 0.95); rg.add(ct); ctt = label(r.ct_text, 2.6, '#46dc96'); rg.add(ctt); }
    g.add(rg); return { r, z, vm, vt, ct, ctt };
  });
  return { group: g, update(u, p) {
    rowsG.forEach((o, i) => {
      const k = ease((u - 0.3 - i * 0.45) / 0.9), len = Math.max(0.18, LEN * o.r.vm * k);
      o.vm.scale.x = len; o.vm.position.x = -2.0 + len / 2; o.vt.position.set(-2.0 + len + 1.0, 0.4, o.z); o.vt.visible = k > 0.15;
      if (o.ct) { const k2 = ease((u - 0.9 - i * 0.45) / 0.9), l2 = Math.max(0.18, LEN * o.r.ct * k2); o.ct.scale.x = l2; o.ct.position.x = -2.0 + l2 / 2; o.ctt.position.set(-2.0 + l2 + 1.0, 0.4, o.z + 0.95); o.ctt.visible = k2 > 0.15; }
    });
    { const zr = -(rows.length - 1) * (both ? 1.3 : 1.1); path(p, [{ p: 0, t: [0.4, 0.4, 0.2], d: 9.5, az: 0.35, pol: 1.15 }, { p: 0.55, t: [0.4, 0.4, zr], d: 12, az: 0, pol: 1.2 }, { p: 1, t: [0.4, 0.4, zr * 0.9], d: 14, az: -0.15, pol: 1.25 }], u); }
  } };
}

// ---------- grid: 3 big VMs against 30 small containers on two servers
function buildGrid(sc) {
  const g = new THREE.Group();
  const mk = (x, label_, c) => {
    const p = block(4.0, 0.3, 4.2, [40, 52, 86]); p.position.set(x, 0.15, 0); g.add(p);
    const rimm = new THREE.Mesh(new THREE.TorusGeometry(0.01, 0.01), new THREE.MeshBasicMaterial()); rimm.visible = false; g.add(rimm);
    const l = label(label_, 3.8, `rgb(${c.join(',')})`); l.position.set(x + (x < 0 ? 0.35 : -0.1), 0.55, 2.7); l.rotation.x = -0.9; l.scale.setScalar(0.85); g.add(l);
  };
  const lc = sc.left.color, rc = sc.right.color;
  mk(-2.5, sc.left.label, lc); mk(2.5, sc.right.label, rc);
  const vms = [], cts = [];
  for (let i = 0; i < sc.left.n; i++) { const b = block(0.95, 2.1, 1.2, lc); b.position.set(-2.5 + (i - 1) * 1.18, 1.35, 0); g.add(b); vms.push(b); }
  const cols = 5; for (let i = 0; i < sc.right.n; i++) { const r = Math.floor(i / cols), c = i % cols; const b = block(0.5, 0.5, 0.5, rc); b.position.set(2.5 + (c - 2) * 0.68, 0.55, (r - 2.5) * 0.66); g.add(b); cts.push(b); }
  return { group: g, update(u, p) {
    vms.forEach((b, i) => { const k = back((u - 0.3 - i * 0.35) / 0.45); b.scale.setScalar(Math.max(0.001, k)); b.position.y = 0.3 + 1.05 * Math.max(0.001, k); });
    cts.forEach((b, i) => { const k = back((u - 0.3 - i * 0.06) / 0.4); b.scale.setScalar(Math.max(0.001, k)); b.position.y = 0.3 + 0.25 * Math.max(0.001, k); });
    path(p, [{ p: 0, t: [-2.5, 1.2, 0], d: 12.5, az: 0.5, pol: 1.15 }, { p: 0.5, t: [2.5, 0.6, 0], d: 13.5, az: -0.4, pol: 1.1 }, { p: 1, t: [0, 0.7, 0.3], d: 21, az: 0, pol: 1.0 }], u);
  } };
}

// ---------- list: two plates with three points each
function buildList(sc) {
  const g = new THREE.Group();
  const secs = ['left', 'right'].map((key, si) => {
    const s = sc[key], sg = new THREE.Group(); const z = si * 5.0 - 2.9;
    const head = block(5.6, 0.9, 0.5, s.color, s.label, '#06101c'); head.position.set(0, 0.45, z); sg.add(head);
    const pts = s.points.map((p, j) => { const b = block(5.2, 0.62, 0.5, [22, 32, 58], p, '#ffffff'); b.position.set(0, 0.31, z + 1.15 + j * 0.9); sg.add(b); return b; });
    g.add(sg); return { sg, head, pts, si, s };
  });
  return { group: g, update(u, p) {
    secs.forEach((o) => {
      const k0 = back((u - o.si * 2.4) / 0.5); o.head.scale.setScalar(Math.max(0.001, k0));
      o.pts.forEach((b, j) => { const k = back((u - o.si * 2.4 - 0.4 - j * 0.45) / 0.5); b.scale.setScalar(Math.max(0.001, k)); b.position.y = 0.31 * Math.max(0.001, k); });
    });
    path(p, [{ p: 0, t: [0, 0.4, -2.2], d: 12.5, az: 0.3, pol: 0.85 }, { p: 0.55, t: [0, 0.2, 2.4], d: 14.5, az: -0.3, pol: 0.75 }, { p: 1, t: [0, 0.2, 1.0], d: 18.5, az: 0, pol: 0.62 }], u);
  } };
}

// ---------- cta: a ring of glowing cubes circling the subscribe card (the card itself is drawn by Python)
function buildCta(sc) {
  const g = new THREE.Group(); const cubes = [];
  const palette = [[60, 190, 255], [70, 220, 150], [255, 140, 90], [200, 140, 255]];
  for (let i = 0; i < 14; i++) { const b = block(0.7, 0.7, 0.7, palette[i % 4], '', '#fff', 0.25); g.add(b); cubes.push(b); }
  return { group: g, update(u, p) {
    cubes.forEach((b, i) => { const a = u * 0.7 + i * (Math.PI * 2 / 14), r = 4.2 + 0.4 * Math.sin(u + i); b.position.set(Math.cos(a) * r, 0.9 + 0.9 * Math.sin(u * 1.3 + i), Math.sin(a) * r * 0.55); b.rotation.set(u + i, u * 0.7, 0); });
    path(p, [{ p: 0, t: [0, 1, 0], d: 18, az: -0.5, pol: 1.25 }, { p: 1, t: [0, 1, 0], d: 14.5, az: 0.5, pol: 1.15 }], u);
  } };
}

const BUILD = { title: buildTitle, stack: buildStack, bars: buildBars, grid: buildGrid, list: buildList, cta: buildCta };

window.initScenes = async (spec) => {
  await document.fonts.load('64px PoppinsB');
  spec.scenes.forEach((sc) => { const o = BUILD[sc.kind](sc); o.group.visible = false; scene.add(o.group); SC.push(o); });
  window.ready = true;
};
window.setState = (i, u, dur) => {
  SC.forEach((o, k) => { o.group.visible = k === i; });
  const acc = [[60, 150, 255], [255, 140, 90], [70, 220, 150]][i % 3];
  glow.material.map = glowTex(acc.join(',')); glow.material.needsUpdate = true;
  SC[i].update(u, Math.min(1, u / Math.max(0.1, dur || 5)));
  renderer.render(scene, camera);
  return true;
};
