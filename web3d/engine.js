// 3D explainer engine. window.setup(spec, shots) builds the scenes; window.frame(t) draws second t (stateless, so frames can be made in any order).
const W = 1280, H = 720;
let R, SC, CAM, DATA, SCENES = [], TL = null, ACC = new THREE.Color(0x4aa3ff);
const PAL = [0x4aa3ff, 0xffb347, 0x5eead4, 0xf472b6, 0xa78bfa, 0xfacc15, 0x86efac, 0xfb7185];
const ease = x => { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); };
const back = x => { x = Math.max(0, Math.min(1, x)); const c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const $ = id => document.getElementById(id);

function labelSprite(title, sub, color) {
  const cv = document.createElement('canvas'); cv.width = 768; cv.height = 256;
  const g = cv.getContext('2d'); g.textAlign = 'center';
  const fit = (txt, px, wt) => { let s = px; g.font = `${wt} ${s}px "DejaVu Sans",Arial,sans-serif`; while (g.measureText(txt).width > 720 && s > 20) { s -= 2; g.font = `${wt} ${s}px "DejaVu Sans",Arial,sans-serif`; } };
  const col = '#' + new THREE.Color(color).getHexString();
  g.fillStyle = 'rgba(8,14,34,0.82)'; const h = sub ? 230 : 140, y0 = sub ? 12 : 58;
  g.beginPath(); g.roundRect(20, y0, 728, h, 28); g.fill();
  g.lineWidth = 6; g.strokeStyle = col; g.stroke();
  fit(title, 78, 'bold'); g.fillStyle = '#fff'; g.fillText(title, 384, sub ? 105 : 148);
  if (sub) { fit(sub, 46, 'normal'); g.fillStyle = '#bcd0f5'; g.fillText(sub, 384, 190); }
  const tex = new THREE.CanvasTexture(cv); tex.anisotropy = 4;
  const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, transparent: true, depthTest: false }));
  sp.scale.set(3.5, 1.17, 1); sp.renderOrder = 10; return sp;
}

function mat(c, e = 0.3) { return new THREE.MeshStandardMaterial({ color: c, emissive: c, emissiveIntensity: e, roughness: 0.35, metalness: 0.25 }); }

function makeShape(shape, color, size) {
  const g = new THREE.Group(), m = mat(color, 0.28);
  const add = (geo, x = 0, y = 0, z = 0, mm = m) => { const o = new THREE.Mesh(geo, mm); o.position.set(x, y, z); g.add(o); return o; };
  const s = size;
  switch (shape) {
    case 'sphere': add(new THREE.SphereGeometry(0.9 * s, 32, 24)); break;
    case 'globe': { add(new THREE.SphereGeometry(1 * s, 32, 24)); const w = new THREE.Mesh(new THREE.SphereGeometry(1.04 * s, 18, 12), new THREE.MeshBasicMaterial({ color: 0xffffff, wireframe: true, transparent: true, opacity: 0.35 })); g.add(w); break; }
    case 'cylinder': add(new THREE.CylinderGeometry(0.8 * s, 0.8 * s, 1.5 * s, 32)); break;
    case 'disc': add(new THREE.CylinderGeometry(1.2 * s, 1.2 * s, 0.25 * s, 40)); break;
    case 'torus': add(new THREE.TorusGeometry(0.8 * s, 0.28 * s, 16, 40)); break;
    case 'cone': add(new THREE.ConeGeometry(0.9 * s, 1.6 * s, 32)); break;
    case 'octa': add(new THREE.OctahedronGeometry(1 * s)); break;
    case 'server': { add(new THREE.BoxGeometry(1.5 * s, 2 * s, 1.1 * s), 0, 0, 0, mat(0x1d2a4d, 0.1)); for (let i = 0; i < 4; i++) add(new THREE.BoxGeometry(1.3 * s, 0.12 * s, 0.05 * s), 0, (0.7 - i * 0.45) * s, 0.58 * s, mat(color, 1.2)); break; }
    case 'cloud': add(new THREE.SphereGeometry(0.7 * s, 24, 18), -0.6 * s, 0, 0); add(new THREE.SphereGeometry(0.9 * s, 24, 18), 0.1 * s, 0.25 * s, 0); add(new THREE.SphereGeometry(0.65 * s, 24, 18), 0.85 * s, -0.05 * s, 0); break;
    case 'chip': { add(new THREE.BoxGeometry(1.8 * s, 0.25 * s, 1.8 * s), 0, 0, 0, mat(0x1d2a4d, 0.1)); add(new THREE.BoxGeometry(1.0 * s, 0.1 * s, 1.0 * s), 0, 0.18 * s, 0, mat(color, 0.9)); for (let i = -2; i <= 2; i++) { add(new THREE.BoxGeometry(0.08 * s, 0.06 * s, 0.35 * s), i * 0.3 * s, 0, 1.05 * s, mat(0xdddddd, 0.2)); add(new THREE.BoxGeometry(0.08 * s, 0.06 * s, 0.35 * s), i * 0.3 * s, 0, -1.05 * s, mat(0xdddddd, 0.2)); } break; }
    case 'slab': add(new THREE.BoxGeometry(4.6 * s, 0.7 * s, 2.6 * s)); break;
    default: add(new THREE.BoxGeometry(1.5 * s, 1.5 * s, 1.5 * s));
  }
  return g;
}

function layout(sc) {
  const n = sc.items.length, out = [];
  sc.items.forEach((it, i) => {
    let p;
    switch (sc.layout) {
      case 'ring': { const a = (i / n) * Math.PI * 2 - Math.PI / 2, r = 2.6 + n * 0.55; p = new THREE.Vector3(Math.cos(a) * r, 0, Math.sin(a) * r); break; }
      case 'stack': p = new THREE.Vector3(0, ((n - 1) / 2 - i) * 2.1, 0); break;
      case 'grid': { const c = Math.ceil(Math.sqrt(n)); p = new THREE.Vector3((i % c - (c - 1) / 2) * 3.6, 0, (Math.floor(i / c) - (Math.ceil(n / c) - 1) / 2) * 3.6); break; }
      case 'bars': p = new THREE.Vector3((i - (n - 1) / 2) * 2.6, 0, 0); break;
      case 'arc': { const a = Math.PI * (0.15 + 0.7 * (n === 1 ? 0.5 : i / (n - 1))); p = new THREE.Vector3(Math.cos(a) * 7 - 0, Math.sin(a) * 0.01, -Math.sin(a) * 6 + 3); p.x = (i - (n - 1) / 2) * 3.8; p.z = -Math.sin(Math.PI * (i / Math.max(1, n - 1))) * 3.5; break; }
      default: p = new THREE.Vector3((i - (n - 1) / 2) * 4.4, Math.sin(i * 1.3) * 0.6, 0);
    }
    out.push(p);
  });
  return out;
}

function buildScene(sc, si, shots) {
  const grp = new THREE.Group(); grp.visible = false; SC.add(grp);
  const pos = layout(sc), items = [], n = sc.items.length;
  const vmax = Math.max(1, ...sc.items.map(i => i.value || 0));
  sc.items.forEach((it, i) => {
    const color = it.color ? new THREE.Color(it.color).getHex() : PAL[i % PAL.length];
    const holder = new THREE.Group(); holder.position.copy(pos[i]);
    let top = 1.2, body;
    if (it.shot && shots[it.shot]) {
      const tex = shots[it.shot].tex, asp = shots[it.shot].asp, w = 9.2, h = w / asp;
      body = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tex, side: THREE.DoubleSide }));
      const frame = new THREE.Mesh(new THREE.BoxGeometry(w + 0.25, h + 0.25, 0.08), mat(color, 0.6)); frame.position.z = -0.06; body.add(frame); top = h / 2 + 0.5;
      holder.add(body);
    } else if (sc.layout === 'bars') {
      const hh = 0.5 + 4.2 * (it.value || 1) / vmax; body = new THREE.Mesh(new THREE.BoxGeometry(1.5, hh, 1.5), mat(color, 0.35)); body.position.y = hh / 2; top = hh + 0.9; holder.add(body);
    } else {
      const size = it.size || (sc.layout === 'stack' ? 1 : 1.15); body = makeShape(it.shape || (sc.layout === 'stack' ? 'slab' : 'box'), color, size); holder.add(body); top = (it.shape === 'slab' || sc.layout === 'stack') ? 0.85 : 1.9 * size;
    }
    const lab = labelSprite(it.label || '', it.sub || '', color); lab.position.set(0, top + 0.35, 0); if (sc.layout === 'stack') { lab.position.set(0, 0.0, 1.7); lab.scale.set(3.4, 1.13, 1); } holder.add(lab);
    holder.scale.setScalar(0.001); grp.add(holder);
    items.push({ holder, body, lab, color, pos: pos[i].clone(), top, isShot: !!(it.shot && shots[it.shot]) });
  });
  // links with travelling packets
  const links = [];
  if (sc.links !== false && sc.layout !== 'bars' && sc.layout !== 'grid' && n > 1) {
    for (let i = 0; i < n - 1; i++) {
      const a = pos[i], b = pos[i + 1], pts = [a, b];
      const line = new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineBasicMaterial({ color: 0x9db8ff, transparent: true, opacity: 0.55 }));
      const pk = new THREE.Mesh(new THREE.SphereGeometry(0.17, 12, 10), new THREE.MeshBasicMaterial({ color: 0xffffff }));
      grp.add(line, pk); links.push({ line, pk, a, b, i });
    }
  }
  const floor = new THREE.GridHelper(60, 60, 0x24407a, 0x14264d); floor.position.y = sc.layout === 'stack' ? -((n) * 1.05) - 1 : sc.items.some(i => i.shot && shots[i.shot]) ? -4.6 : -1.6; grp.add(floor);
  const center = new THREE.Vector3(); pos.forEach(p => center.add(p)); center.divideScalar(Math.max(1, n));
  return { sc, grp, items, links, center, pos };
}

function timeline(spec) {
  let t = 0; const scenes = [];
  spec.scenes.forEach((s, si) => {
    const sc = { start: t, beats: [] };
    s.beats.forEach(b => { sc.beats.push({ start: b.start, dur: b.dur, focus: b.focus, cam: b.cam || null, caption: b.caption || '' }); });
    sc.end = sc.beats[sc.beats.length - 1].start + sc.beats[sc.beats.length - 1].dur; sc.start = sc.beats[0].start; scenes.push(sc); t = sc.end;
  });
  return { scenes, total: t };
}

function pose(S, sc, bi, t) {
  const b = TL.scenes[S.idx].beats[bi], s = t - b.start;
  const lay = S.sc.layout, n = S.items.length;
  const wide = b.focus === undefined || b.focus === null || b.focus < 0;
  if (wide && !b.cam) return poseWide(S, t);
  const tgt = wide ? S.center.clone() : S.pos[Math.min(b.focus, n - 1)].clone();
  const look = tgt.clone(); look.y += (lay === 'bars' ? 1.6 : 0.9);
  if (!wide && S.items[Math.min(b.focus, n - 1)].isShot && !b.cam) { look.y = tgt.y - 0.5; return { p: new THREE.Vector3(tgt.x + 1.6 * Math.sin(t * 0.2), tgt.y - 0.2, tgt.z + 11.2 - 1.4 * ease(s / Math.max(2, b.dur))), look }; }
  let off, cam = b.cam || null;
  if (cam === 'wide') return poseWide(S, t);
  if (cam === 'top') off = new THREE.Vector3(0.5 * Math.sin(t * 0.2), 10, 5.5);
  else if (cam === 'low') off = new THREE.Vector3(4 * Math.sin(t * 0.15), -0.2, 8.5);
  else if (cam === 'dolly') off = new THREE.Vector3(1.4 * Math.sin(t * 0.2), 2, 15 - 6 * ease(s / Math.max(2, b.dur)));
  else if (lay === 'ring' && Math.hypot(tgt.x, tgt.z) > 1) {
    const a = Math.atan2(tgt.z, tgt.x) + 0.14 * Math.sin(t * 0.25), r = 9.5;
    off = new THREE.Vector3(Math.cos(a) * r - tgt.x + tgt.x * 0, 2.8, Math.sin(a) * r);
    return { p: new THREE.Vector3(tgt.x + Math.cos(a) * 9, 2.8, tgt.z + Math.sin(a) * 9), look };
  }
  else if (lay === 'stack') off = new THREE.Vector3(3.5 + 1.5 * Math.sin(t * 0.2), 1.2 + 0.4 * Math.sin(t * 0.3), 8.4);
  else if (lay === 'bars') off = new THREE.Vector3(4 * Math.sin(t * 0.14), 3.6, 12);
  else off = new THREE.Vector3(3 * Math.sin(t * 0.17 + bi), 1.8 + 0.5 * Math.sin(t * 0.23), 8.6);
  return { p: look.clone().add(off), look };
}

function sceneAt(t) { let k = 0; for (let i = 0; i < TL.scenes.length; i++) { if (t >= TL.scenes[i].start) k = i; } return k; }

window.setup = async function (spec, shots) {
  DATA = spec; ACC = new THREE.Color().setRGB(spec.accent[0] / 255, spec.accent[1] / 255, spec.accent[2] / 255);
  document.documentElement.style.setProperty('--acc', '#' + ACC.getHexString());
  const cv = $('c'); cv.width = W; cv.height = H; cv.style.width = W + 'px'; cv.style.height = H + 'px';
  R = new THREE.WebGLRenderer({ canvas: cv, antialias: true, preserveDrawingBuffer: false }); R.setSize(W, H, false); R.setPixelRatio(1);
  SC = new THREE.Scene(); SC.background = new THREE.Color(0x070b18); SC.fog = new THREE.Fog(0x070b18, 22, 70);
  CAM = new THREE.PerspectiveCamera(52, W / H, 0.1, 120);
  SC.add(new THREE.AmbientLight(0x7a8cc0, 0.9)); const dl = new THREE.DirectionalLight(0xffffff, 1.4); dl.position.set(5, 9, 7); SC.add(dl);
  const pl = new THREE.PointLight(ACC.getHex(), 1.2, 40); pl.position.set(-6, 4, 4); SC.add(pl);
  const st = []; for (let i = 0; i < 700; i++) { const r = 30 + Math.random() * 30, a = Math.random() * 6.283, b = (Math.random() - 0.5) * 2; st.push(Math.cos(a) * r, b * 25 + 8, Math.sin(a) * r); }
  const sg = new THREE.BufferGeometry(); sg.setAttribute('position', new THREE.Float32BufferAttribute(st, 3));
  SC.add(new THREE.Points(sg, new THREE.PointsMaterial({ color: 0xaac4ff, size: 0.18, sizeAttenuation: true })));
  const sh = {};
  for (const [k, v] of Object.entries(shots || {})) {
    await new Promise(res => { const im = new Image(); im.onload = () => { const tex = new THREE.Texture(im); tex.needsUpdate = true; tex.anisotropy = 4; sh[k] = { tex, asp: im.width / im.height }; res(); }; im.onerror = res; im.src = v; });
  }
  TL = timeline(spec);
  SCENES = spec.scenes.map((s, i) => { const S = buildScene(s, i, sh); S.idx = i; return S; });
  return TL.total;
};

window.frame = function (t) {
  const si = sceneAt(t), S = SCENES[si], T = TL.scenes[si];
  SCENES.forEach((x, i) => x.grp.visible = i === si);
  const lt = t - T.start;
  let bi = 0; for (let i = 0; i < T.beats.length; i++) if (t >= T.beats[i].start) bi = i;
  const b = T.beats[bi];
  // reveal times: first beat whose focus is the item; unfocused items come in with the scene
  S.items.forEach((it, i) => {
    let rt = T.start + 0.3 + i * 0.12; for (const bb of T.beats) { if (bb.focus === i) { rt = bb.start; break; } }
    if (S.sc.reveal === 'all' || S.sc.headline || T.beats[0].focus < 0) rt = T.start + 0.3 + i * 0.15;
    const a = (t - rt) / 0.9, sc = a <= 0 ? 0.001 : Math.max(0.001, back(a));
    const active = b.focus === i; const pulse = active ? 1 + 0.06 * Math.sin(t * 4) : 1;
    it.holder.scale.setScalar(sc * pulse);
    it.holder.rotation.y = (it.isShot ? 0.12 * Math.sin(t * 0.4) : S.sc.layout === 'stack' ? 0 : 0.35 * Math.sin(t * 0.5 + i)) + (it.body && it.body.isMesh && it.body.material && it.body.material.map ? 0 : 0);
    it.holder.position.y = it.pos.y + (S.sc.layout === 'stack' ? 0 : 0.18 * Math.sin(t * 1.2 + i));
    it.lab.material.opacity = active ? 1 : 0.55;
    it.revealed = a > 0.05;
  });
  S.links.forEach(l => { const vis = S.items[l.i].revealed && S.items[l.i + 1].revealed; l.line.visible = vis; l.pk.visible = vis; const ph = (t * 0.45 + l.i * 0.37) % 1; l.pk.position.lerpVectors(l.a, l.b, ph); });
  // camera blend from previous beat pose (or wide establishing shot)
  const cur = pose(S, T, bi, t), prev = bi > 0 ? pose(S, T, bi - 1, t) : poseWide(S, t);
  const k = ease((t - b.start) / (bi === 0 ? 2.4 : 1.5));
  CAM.position.lerpVectors(prev.p, cur.p, k); const look = new THREE.Vector3().lerpVectors(prev.look, cur.look, k); CAM.lookAt(look);
  R.render(SC, CAM);
  // overlays
  const fadeIn = Math.max(0, 1 - lt / 0.5), fadeOut = Math.max(0, 1 - (T.end - t) / 0.5);
  $('fade').style.opacity = Math.max(fadeIn, fadeOut).toFixed(3);
  $('chip').textContent = S.sc.title || ''; $('chip').style.display = S.sc.title ? 'block' : 'none';
  const cap = $('cap'); cap.textContent = b.caption; const bl = t - b.start; cap.style.opacity = b.caption ? Math.min(1, bl / 0.4, (b.start + b.dur - t) / 0.3 + 0.2).toFixed(3) : 0;
  const hv = (S.sc.headline && DATA.headline && bi <= (S.sc.headline_beats || 1) - 1) ? 1 : 0;
  const hd = $('head'); if (hv && !hd.childNodes.length) { DATA.headline.forEach(l => { const s = document.createElement('span'); s.textContent = l; hd.appendChild(s); }); }
  hd.style.opacity = hv ? Math.min(1, (t - T.start) / 0.6) : 0; $('asksub').style.opacity = 0;
  if (hv) { $('cap').style.opacity = 0; }
  $('bar').style.width = (t / TL.total * W) + 'px';
};

function poseWide(S, t) {
  const n = S.items.length, lay = S.sc.layout, R0 = (lay === 'ring' ? 12 + n * 1.2 : lay === 'stack' ? 11 : 10 + n * 1.6);
  const k = S.sc.headline ? 0.75 : 1;
  const p = S.center.clone().add(new THREE.Vector3(Math.sin(t * 0.12) * R0 * 0.3, 3 + R0 * 0.3 * k, R0 * 1.15 * k));
  const look = S.center.clone(); if (S.sc.headline) { look.x -= R0 * 0.42; look.y += 1.2; p.x -= R0 * 0.14; }
  return { p, look };
}
