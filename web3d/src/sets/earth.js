// Realistic Earth from NASA imagery: day and night sides, city lights, clouds, sun glint, atmosphere. Dots, arcs and pins sit on true coordinates.
import * as THREE from 'three';
import { V, loadTex, prog, outCubic, smooth, smoother, lerp, clamp01, rng } from '../util.js';
import { pose } from '../cam.js';

const R = 5;
export const dir = (lat, lon) => { const a = lat * Math.PI / 180, b = lon * Math.PI / 180; return V(Math.cos(a) * Math.cos(b), Math.sin(a), -Math.cos(a) * Math.sin(b)); };

export default class Earth {
  static async create(d, api) {
    const s = new Earth(); s.d = d; s.api = api; const sc = s.scene = new THREE.Scene(); sc.background = new THREE.Color(0x010207);
    const [day, night, height, water, clouds] = await Promise.all([loadTex('assets/earth/day.jpg'), loadTex('assets/earth/night.jpg'), loadTex('assets/earth/height.jpg', false), loadTex('assets/earth/water.jpg', false), loadTex('assets/earth/clouds.jpg', false)]);
    for (const t of [day, night, height, water, clouds]) { t.wrapS = THREE.RepeatWrapping; t.anisotropy = 12; }
    const sun = dir(...(d.sun || [12, 20])).normalize(); s.sun = sun;
    const u = s.u = { day: { value: day }, night: { value: night }, height: { value: height }, water: { value: water }, clouds: { value: clouds }, sun: { value: sun }, shift: { value: 0 }, lights: { value: d.lights ?? 1 }, cloudK: { value: d.clouds ?? .85 } };
    const mat = new THREE.ShaderMaterial({
      uniforms: u, vertexShader: `varying vec2 vU; varying vec3 vN, vW, vT; void main(){ vU=uv; vN=normalize(mat3(modelMatrix)*normal); vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; vT=normalize(cross(vec3(0.,1.,0.),vN)+vec3(1e-5)); gl_Position=projectionMatrix*viewMatrix*w; }`,
      fragmentShader: `uniform sampler2D day,night,height,water,clouds; uniform vec3 sun; uniform float shift,lights,cloudK; varying vec2 vU; varying vec3 vN,vW,vT;
        void main(){ vec3 N=normalize(vN), T=normalize(vT), B=cross(N,T), E=normalize(cameraPosition-vW); vec2 px=vec2(1./2048.,1./1024.);
          float hx=texture2D(height,vU+vec2(px.x,0.)).r-texture2D(height,vU-vec2(px.x,0.)).r, hy=texture2D(height,vU+vec2(0.,px.y)).r-texture2D(height,vU-vec2(0.,px.y)).r;
          vec3 n=normalize(N-T*hx*1.7-B*hy*1.7); float w=texture2D(water,vU).r; n=normalize(mix(n,N,w));
          float raw=dot(N,sun), nl=dot(n,sun), lit=smoothstep(-.12,.22,raw);
          vec2 cu=vU+vec2(shift,0.); float cl=pow(texture2D(clouds,cu).r,1.15)*cloudK; float sh=pow(texture2D(clouds,cu+vec2(dot(sun,T),dot(sun,B))*.0022).r,1.2)*cloudK;
          vec3 dcol=texture2D(day,vU).rgb; dcol=mix(dcol,mix(vec3(dot(dcol,vec3(.3,.5,.2))),dcol,.62)*vec3(.72,.98,1.02)+vec3(.001,.006,.012),w); dcol=mix(vec3(dot(dcol,vec3(.3,.59,.11))),dcol,.9); vec3 c=dcol*(max(nl,0.)*1.75+.012)*(1.-sh*.55);
          vec3 hv=normalize(sun+E); float hd=max(dot(n,hv),0.); float sp=pow(hd,26.)*.10+pow(hd,120.)*.20; float fr=pow(1.-max(dot(n,E),0.),4.); c+=vec3(1.,.90,.74)*sp*w*(.7+2.*fr)*step(0.,raw)*(1.-cl*.8);
          vec3 cc=vec3(1.)*(max(raw,0.)*1.7+.01); cc=mix(cc,cc*vec3(1.25,.72,.5),smoothstep(.28,.0,raw)); c=mix(c,cc,cl*smoothstep(-.05,.1,raw+.05));
          vec3 g=texture2D(night,vU).rgb; float L=max(0.,g.r*1.35-g.g*.55-g.b*.32); vec3 city=vec3(1.,.66,.34)*(pow(L*2.6,1.35)*5.5)*lights; vec3 ng=g*vec3(.42,.52,.70)*.34+city*(1.-cl*.72);
          ng+=vec3(.10,.15,.26)*cl*.045; c+=ng*(1.-lit);
          float rim=pow(1.-max(dot(N,E),0.),3.1); vec3 atm=mix(vec3(.10,.28,.95),vec3(.36,.62,1.),smoothstep(-.1,.6,raw)); c+=atm*rim*(smoothstep(-.35,.45,raw)*1.25+.05);
          c+=vec3(1.,.38,.12)*rim*smoothstep(.22,.0,abs(raw-.02))*.35; gl_FragColor=vec4(c,1.); }` });
    s.globe = new THREE.Mesh(new THREE.SphereGeometry(R, 160, 110), mat); sc.add(s.globe);
    const halo = new THREE.Mesh(new THREE.SphereGeometry(R * 1.16, 96, 64), new THREE.ShaderMaterial({ side: THREE.BackSide, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { sun: { value: sun }, R0: { value: R } },
      vertexShader: `varying vec3 vW; void main(){ vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }`,
      fragmentShader: `uniform vec3 sun; uniform float R0; varying vec3 vW; void main(){ vec3 D=normalize(vW-cameraPosition); float b=dot(-cameraPosition,D); vec3 P=cameraPosition+D*b; float r=length(P)/R0; float h=max(0.,r-1.)/.16; float a=exp(-h*7.5)*step(1.,r)+0.; float l=dot(normalize(P),sun); float k=smoothstep(-.45,.55,l); vec3 c=mix(vec3(.09,.25,.95),vec3(.40,.66,1.),k); c=mix(c,vec3(1.,.45,.2),smoothstep(.25,0.,abs(l+.02))*.35); gl_FragColor=vec4(c*a*(k*1.35+.05),1.); }` })); sc.add(halo);
    // stars
    const r = rng(5), N = 5200, ps = new Float32Array(N * 3), cs = new Float32Array(N * 3), ss = new Float32Array(N);
    for (let i = 0; i < N; i++) { const z = r() * 2 - 1, a = r() * 6.2832, q = Math.sqrt(1 - z * z); ps.set([q * Math.cos(a) * 180, z * 180, q * Math.sin(a) * 180], i * 3); const m = Math.pow(r(), 5) * 1.6 + .10, t = r(); cs.set([m * (t < .3 ? 1.1 : .9), m * .95, m * (t < .3 ? .8 : 1.15)], i * 3); ss[i] = 1.3 + Math.pow(r(), 8) * 3.2; }
    const sg = new THREE.BufferGeometry(); sg.setAttribute('position', new THREE.BufferAttribute(ps, 3)); sg.setAttribute('color', new THREE.BufferAttribute(cs, 3)); sg.setAttribute('sz', new THREE.BufferAttribute(ss, 1));
    sc.add(new THREE.Points(sg, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { k: { value: api.pr } }, vertexShader: `attribute float sz; attribute vec3 color; uniform float k; varying vec3 c; void main(){ c=color; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); gl_PointSize=sz*k*1.5; }`, fragmentShader: `varying vec3 c; void main(){ float d=length(gl_PointCoord-.5); gl_FragColor=vec4(c*smoothstep(.5,.0,d),1.); }` })));
    s.pts = {}; (d.points || []).forEach(p => { s.pts[p.id] = { ...p, dir: dir(p.lat, p.lon) }; });
    s.dots = []; for (const a of api.acts.filter(a => a.act === 'dots')) s.addDots(a, typeof a.set === 'string' ? (api.data[a.set] || d[a.set] || []) : a.set);
    s.arcs = api.acts.filter(a => a.act === 'arc').map(a => s.addArc(a)); s.pins = api.acts.filter(a => a.act === 'pin').map(a => s.addPin(a));
    return s;
  }
  addDots(a, list) {
    if (!list.length) return; const n = list.length, g = new THREE.InstancedBufferGeometry(), q = new THREE.PlaneGeometry(1, 1); g.index = q.index; g.attributes.position = q.attributes.position; g.attributes.uv = q.attributes.uv;
    const P = new Float32Array(n * 3), D = new Float32Array(n), S = new Float32Array(n), o = dir(...(a.from || [20, 0])), r = rng(9);
    list.forEach((p, i) => { const v = dir(p[0], p[1]); P.set(v.toArray(), i * 3); D[i] = Math.acos(clamp01((v.dot(o) + 1) / 2) * 2 - 1) / Math.PI + r() * .1; S[i] = Math.pow(p[2] || 1, .36); });
    g.setAttribute('iP', new THREE.InstancedBufferAttribute(P, 3)); g.setAttribute('iD', new THREE.InstancedBufferAttribute(D, 1)); g.setAttribute('iS', new THREE.InstancedBufferAttribute(S, 1)); g.instanceCount = n;
    const u = { t: { value: 0 }, c: { value: new THREE.Color(a.color || '#ffc36b') }, sz: { value: (a.size || 1) * .036 }, R: { value: R * 1.006 }, o: { value: 1 } };
    const m = new THREE.Mesh(g, new THREE.ShaderMaterial({ uniforms: u, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, vertexShader: `attribute vec3 iP; attribute float iD,iS; uniform float t,sz,R; varying vec2 q; varying float k; void main(){ q=uv-.5; float a=clamp((t-iD)*5.5,0.,1.); k=a; float pop=1.+1.6*(1.-a)*a*4.*.6; vec3 N=normalize(iP), T=normalize(cross(vec3(0.,1.,0.),N)), B=cross(N,T); vec3 w=N*R+(T*position.x+B*position.y)*sz*iS*4.2*pop*step(.001,a); gl_Position=projectionMatrix*viewMatrix*vec4(w,1.); }`,
      fragmentShader: `uniform vec3 c; uniform float o; varying vec2 q; varying float k; void main(){ float d=length(q)*2.; float core=smoothstep(.27,.17,d), gl=pow(max(0.,1.-d),2.6)*.62; gl_FragColor=vec4((vec3(1.,.94,.84)*core*2.0+c*gl*.9)*k*o,1.); }` })); m.frustumCulled = false; this.scene.add(m); this.dots.push({ a, u });
  }
  addArc(a) {
    const A = this.pts[a.from].dir, B = this.pts[a.to].dir, an = A.angleTo(B), n = 120, pts = []; const h = Math.min(.42, .10 + an * .20) * (a.height ?? 1);
    for (let i = 0; i <= n; i++) { const k = i / n, w = Math.sin(an) < 1e-4 ? A.clone() : A.clone().multiplyScalar(Math.sin((1 - k) * an) / Math.sin(an)).addScaledVector(B, Math.sin(k * an) / Math.sin(an)); pts.push(w.normalize().multiplyScalar(R * (1.004 + h * Math.sin(Math.PI * k)))); }
    const cu = new THREE.CatmullRomCurve3(pts), u = { h: { value: 0 }, f: { value: 1 }, c: { value: new THREE.Color(a.color || this.api.accent) } };
    const m = new THREE.Mesh(new THREE.TubeGeometry(cu, 140, .013 * (a.width || 1), 6), new THREE.ShaderMaterial({ uniforms: u, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, vertexShader: `varying float x; void main(){ x=uv.x; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`, fragmentShader: `uniform float h,f; uniform vec3 c; varying float x; void main(){ if(x>h) discard; float hd=smoothstep(.10,0.,h-x)*step(h,.999); gl_FragColor=vec4((c*(1.15+.5*x)+vec3(1.)*hd*3.2)*f,1.); }` })); this.scene.add(m);
    const head = this.glow(.34, a.color || this.api.accent); return { a, u, cu, head, m };
  }
  glow(size, color) { const m = new THREE.Mesh(new THREE.PlaneGeometry(size, size), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { c: { value: new THREE.Color(color) }, k: { value: 0 } }, vertexShader: `varying vec2 q; void main(){ q=uv-.5; vec4 p=modelViewMatrix*vec4(0.,0.,0.,1.); p.xy+=position.xy; gl_Position=projectionMatrix*p; }`, fragmentShader: `uniform vec3 c; uniform float k; varying vec2 q; void main(){ float d=length(q)*2.; gl_FragColor=vec4((c*pow(max(0.,1.-d),2.4)*1.6+vec3(1.)*smoothstep(.2,.08,d)*2.)*k,1.); }` })); this.scene.add(m); return m; }
  addPin(a) {
    const p = this.pts[a.on], c = a.color || '#ffffff', ring = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: { k: { value: 0 }, c: { value: new THREE.Color(c) } }, vertexShader: `varying vec2 q; void main(){ q=uv-.5; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`, fragmentShader: `uniform float k; uniform vec3 c; varying vec2 q; void main(){ float d=length(q)*2.; float w=.05, r=k*.92; float g=smoothstep(w,0.,abs(d-r))*(1.-k)*2.4; float dot_=smoothstep(.13,.09,d)*step(.0001,k)*2.6; gl_FragColor=vec4(c*(g+dot_),1.); }` }));
    ring.position.copy(p.dir).multiplyScalar(R * 1.007); ring.lookAt(p.dir.clone().multiplyScalar(R * 2)); ring.scale.setScalar(.62); this.scene.add(ring); return { a, ring };
  }
  shot(s) {
    s = typeof s === 'string' ? { on: s } : (s || {});
    if (s.fit) { const c = V(); s.fit.forEach(i => c.add(this.pts[i].dir)); c.normalize(); let m = 0; s.fit.forEach(i => m = Math.max(m, c.angleTo(this.pts[i].dir))); s = { lat: Math.asin(c.y) * 180 / Math.PI + (s.tilt ?? 0), lon: Math.atan2(-c.z, c.x) * 180 / Math.PI, dlat: 0, alt: Math.max(.62, Math.sin(m) / Math.tan(.15) * .92 + Math.cos(m) - 1 + (s.pad ?? .25)), ...s }; } let lat = s.lat ?? 18, lon = s.lon ?? 60; if (s.on && this.pts[s.on]) { lat = this.pts[s.on].lat; lon = this.pts[s.on].lon; }
    const alt = s.alt ?? 2.1, D = dir(lat, lon), side = s.side ?? 0; const c = dir(lat + (s.dlat ?? -8), lon + (s.dlon ?? 0)).multiplyScalar(R * (1 + alt));
    const look = s.look === 'surface' ? D.clone().multiplyScalar(R * (s.depth ?? .96)) : V(); return pose(c, look, s.fov ?? 30, { shift: s.shift ?? [side * .18, 0], dolly: s.dolly ?? .05, az: s.az ?? .10, el: s.el ?? 0, move: s.move ?? 2.6, cut: s.cut });
  }
  anchor(id) { const p = this.pts[id]; return p ? p.dir.clone().multiplyScalar(R * 1.01) : null; }
  visible(id, cam) { const p = this.pts[id]; if (!p) return true; const w = p.dir.clone().multiplyScalar(R); return cam.position.clone().sub(w).normalize().dot(p.dir) > .12; }
  update(t) {
    this.u.shift.value = -t * .00035;
    for (const d of this.dots) { d.u.t.value = prog(t, d.a.t, d.a.dur || 3.2, x => clamp01(x)) * 1.35; d.u.o.value = d.a.until ? 1 - prog(t, d.a.until, .8) : 1; }
    for (const a of this.arcs) { const k = prog(t, a.a.t, a.a.dur || 1.5, smooth); a.u.h.value = k; a.u.f.value = a.a.hold === false ? 1 - prog(t, a.a.t + (a.a.dur || 1.5) + .6, .9) : 1; a.m.visible = k > 0 && a.u.f.value > 0; a.head.visible = k > 0 && k < 1; a.head.material.uniforms.k.value = Math.min(1, k * 8, (1 - k) * 8); if (a.head.visible) a.head.position.copy(a.cu.getPointAt(k)); }
    for (const p of this.pins) p.ring.material.uniforms.k.value = Math.max(0, Math.min(.9999, prog(t, p.a.t, 1.5, outCubic)));
  }
  look() { return { bloom: .75, threshold: .85, exposure: this.d.exposure ?? 1.0, vignette: .55, sat: 1.1, contrast: 1.06, grain: .022 }; }
}
