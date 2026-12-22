// Camera operator: every beat has one pose. The camera glides to it once, then keeps pushing slowly in the SAME direction. It never sways back.
import * as THREE from 'three';
import { smoother, smooth, lerp, clamp01, V } from './util.js';

export const pose = (pos, look, fov = 34, o = {}) => ({ pos: pos.clone ? pos.clone() : V(...pos), look: look.clone ? look.clone() : V(...look), fov, shift: o.shift || [0, 0], dolly: o.dolly ?? 0.07, az: o.az ?? 0.05, el: o.el ?? 0, move: o.move, cut: !!o.cut, focus: o.focus, aperture: o.aperture, track: o.track });
const sph = new THREE.Spherical(), sa = new THREE.Spherical(), sb = new THREE.Spherical();

function drifted(p, k) {   // k 0..1: how far into this beat
  const off = p.pos.clone().sub(p.look); sph.setFromVector3(off); sph.radius *= 1 - p.dolly * k; sph.theta += p.az * k; sph.phi = Math.max(0.05, Math.min(Math.PI - 0.05, sph.phi - p.el * k));
  const look = p.look.clone(); if (p.track) look.addScaledVector(V(...p.track), k);
  const rad = sph.radius; return { pos: off.setFromSpherical(sph).add(look), look, fov: p.fov, shift: p.shift, focus: p.focus ?? rad, aperture: p.aperture };
}
function blend(a, b, k) {
  const look = a.look.clone().lerp(b.look, k); sa.setFromVector3(a.pos.clone().sub(a.look)); sb.setFromVector3(b.pos.clone().sub(b.look));
  let dt = sb.theta - sa.theta; while (dt > Math.PI) dt -= 2 * Math.PI; while (dt < -Math.PI) dt += 2 * Math.PI;
  sph.set(lerp(sa.radius, sb.radius, k), lerp(sa.phi, sb.phi, k), sa.theta + dt * k);
  const F = (x, y) => x === undefined && y === undefined ? undefined : lerp(x ?? y, y ?? x, k);
  return { pos: V().setFromSpherical(sph).add(look), look, fov: lerp(a.fov, b.fov, k), shift: [lerp(a.shift[0], b.shift[0], k), lerp(a.shift[1], b.shift[1], k)], focus: F(a.focus, b.focus), aperture: F(a.aperture, b.aperture) };
}
export class Rig {
  constructor(keys) {      // [{t, end, pose}]
    this.k = keys;      // when two ideas share nearly the same view the camera carries on inwards, it never pulls back a little and pushes in again
    for (let i = 1; i < keys.length; i++) { const p = keys[i].pose, e = this.endOf(i - 1), r1 = e.pos.distanceTo(e.look), off = p.pos.clone().sub(p.look), r0 = off.length(), q = r1 / r0; if (q > .78 && q < 1 && e.look.distanceTo(p.look) < r0 * .3) p.pos.copy(p.look).add(off.multiplyScalar(q)); }
  }
  at(t) {
    let i = 0; while (i + 1 < this.k.length && t >= this.k[i + 1].t) i++;
    const K = this.k[i], d = K.end - K.t, here = drifted(K.pose, smooth(clamp01((t - K.t) / d)));
    if (i === 0 || K.pose.cut) return here;
    const P = this.k[i - 1], from = this.endOf(i - 1), mv = Math.min(K.pose.move ?? 2.0, d * 0.75);
    return blend(from, here, smoother((t - K.t) / mv));
  }
  endOf(i) { const K = this.k[i]; return drifted(K.pose, 1); }
}
