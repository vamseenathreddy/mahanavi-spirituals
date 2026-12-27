// On-screen typography: chapter titles, key lines, labels tied to real points in the 3D picture, dialogue cards, counters, "now you know" moments.
import { W, H, prog, outCubic, outQuint, smooth, smoother, inOut, clamp, clamp01, lerp } from './util.js';

const el = (cls, html = '', p = document.getElementById('ui')) => { const e = document.createElement('div'); e.className = cls; e.innerHTML = html; p.appendChild(e); e.style.opacity = 0; return e; };
const esc = s => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const rich = s => esc(s).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/\n/g, '<br>');
const lines = s => rich(s).split('<br>').map(l => `<span class="ln"><span class="li">${l}</span></span>`).join('');
const NS = 'http://www.w3.org/2000/svg';

// Shorts captions: two to four words at a time, the word being said lights up. words = [[text, start, end]]
export function chunks(words, max = 18) {
  const out = []; let cur = [], len = 0;
  for (const w of words) {
    if (cur.length && (len + w[0].length + 1 > max || cur.length >= 4)) { out.push(cur); cur = []; len = 0; }
    cur.push(w); len += w[0].length + 1;
    if (/[.?!,:;]["')]?$/.test(w[0])) { out.push(cur); cur = []; len = 0; }
  }
  if (cur.length) out.push(cur); return out;
}
export class Overlay {
  constructor(spec) {
    this.s = spec; const root = document.documentElement.style; root.setProperty('--acc', spec.accentCss); root.setProperty('--warm', spec.warmCss || '#ffc36b');
    this.scrim = el('scrim'); this.scrimL = el('scrimL'); this.glow = el('ahaglow'); this.svg = document.createElementNS(NS, 'svg'); this.svg.setAttribute('class', 'wires'); this.svg.setAttribute('viewBox', `0 0 ${W} ${H}`); document.getElementById('ui').appendChild(this.svg);
    this.brand = el('brand', `<i></i>${esc(spec.brand || 'REDDY LINUX')}`); this.dock = el('dock'); this.credit = el('credit'); this.items = []; this.tall = !!spec.portrait; this.f = this.tall ? .55 : 1;
    this.caps = this.tall ? chunks(spec.scenes.flatMap(s => s.beats.flatMap(b => b.words || []))).map(c => ({ w: c, e: el('cap', c.map(x => `<span>${esc(x[0])}</span>`).join(' ')), t0: c[0][1] - .06 })) : [];
    this.caps.forEach((c, i) => { const n = this.caps[i + 1], last = c.w[c.w.length - 1][2]; c.t1 = n ? Math.min(n.t0, last + .7) : spec.total + 1; });
    this.bar = el('bar', spec.scenes.map(() => '<u><s></s></u>').join('')); this.fill = [...this.bar.querySelectorAll('s')]; [...this.bar.querySelectorAll('u')].forEach((u, i) => { u.style.flexGrow = Math.max(.02, spec.scenes[i].end - spec.scenes[i].start); });
    if (spec.headline) { const h = el('headline', lines(spec.headline.join('\n')) + (spec.kicker ? `<div class="kick">${rich(spec.kicker)}</div>` : '')); const t0 = spec.scenes[0].start + (spec.headlineAt ?? .5); this.items.push({ k: 'headline', e: h, t0, t1: t0 + (spec.headlineFor ?? 4.6), si: 0 }); }
    spec.scenes.forEach((sc, si) => {
      if (sc.title && !(si === 0 && spec.headline)) { const e = el('chapter', `<div class="no">${String(sc.no).padStart(2, '0')}</div>${lines(sc.title)}`); this.items.push({ k: 'chapter', e, t0: sc.start + .35, t1: sc.start + 3.1, si }); }
      for (const a of sc.acts) {
        const T1 = a.until ?? a.end; const base = { a, t0: a.t, t1: T1, si };
        if (a.act === 'key') this.items.push({ k: 'key', e: el('key' + (a.pos ? ' ' + a.pos : ''), `<div class="tick"></div>${lines(a.text)}`), ...base });
        if (a.act === 'aha') this.items.push({ k: 'aha', e: el('aha', `<div class="lab"><i></i>${esc(a.label || 'NOW YOU KNOW')}<i></i></div>${lines(a.text)}`), ...base });
        if (a.act === 'num') this.items.push({ k: 'num', e: el('num' + (a.pos ? ' ' + a.pos : ''), `<div class="v"></div><div class="l">${rich(a.label || '')}</div>`), ...base });
        if (a.act === 'label' || (a.act === 'pin' && a.label)) { const g = document.createElementNS(NS, 'g'); g.innerHTML = '<path fill="none" stroke-width="2.5"/><circle r="6"/><circle class="hal" r="13" fill="none" stroke-width="2"/>'; this.svg.appendChild(g); this.items.push({ k: 'label', e: el('label', `<div class="t">${rich(a.label)}</div>${a.sub ? `<div class="s">${rich(a.sub)}</div>` : ''}`), g, ...base }); }
        if (a.act === 'talk') this.items.push({ k: 'talk', e: el('talk ' + (a.who || 'a'), `${a.name ? `<div class="n">${esc(a.name)}</div>` : ''}<div class="t">${rich(a.text)}</div>`), ...base });
        if (a.act === 'quiz') this.items.push({ k: 'quiz', e: el('quiz', `<div class="lab"><i></i>TAKE A GUESS<i></i></div><div class="q">${rich(a.q)}</div><div class="os">${a.options.map((o, i) => `<div class="o"><em>${'ABC'[i]}</em><span>${rich(o)}</span></div>`).join('')}</div><svg class="ring" viewBox="0 0 100 100"><circle cx="50" cy="50" r="42"/><circle class="p" cx="50" cy="50" r="42" pathLength="100"/><text x="50" y="53">3</text></svg>`), ...base });
        if (a.act === 'subscribe') this.items.push({ k: 'sub', e: el('sub', '<div class="btn"><span class="a">Subscribe</span><span class="b">Subscribed</span></div><svg class="bell" viewBox="0 0 24 24"><path d="M12 22a2.2 2.2 0 0 0 2.2-2h-4.4A2.2 2.2 0 0 0 12 22zm7-6v-5a7 7 0 0 0-5.5-6.8V3.5a1.5 1.5 0 0 0-3 0v.7A7 7 0 0 0 5 11v5l-1.8 1.8a.7.7 0 0 0 .5 1.2h16.6a.7.7 0 0 0 .5-1.2z"/></svg><svg class="ptr" viewBox="0 0 24 24"><path d="M4 2l15 11.2-6.6.7 3.7 7.3-2.7 1.3-3.6-7.3L4 20z"/></svg>'), ...base, t1: a.t + 6 * this.f });
        if (a.act === 'list') this.items.push({ k: 'list', e: el('list', a.items.map(x => `<div class="r"><i></i><span>${rich(x)}</span></div>`).join('')), ...base });
      }
    });
  }
  show(e, o) { const v = o > .002; if (e.__v !== v) { e.style.display = v ? '' : 'none'; e.__v = v; } if (v) e.style.opacity = o.toFixed(3); return v; }
  rise(e, t, t0, d = .8, st = .09) { e.querySelectorAll('.li').forEach((l, i) => { const k = outQuint((t - t0 - i * st) / d); l.style.transform = `translateY(${((1 - k) * 108).toFixed(2)}%)`; }); }
  // ctx: {si, sc, anchor(id) -> {x,y,ok}, credit}
  draw(t, ctx) {
    const S = this.s, sc = S.scenes[ctx.si]; let low = 0, left = 0, aha = 0; let quiet = 1;
    this.show(this.brand, prog(t, .2, .8, outCubic) * .92); const placed = [];
    for (const it of this.items) {
      const { e, t0, t1, a } = it; if (t < t0 - .05 || t > t1 + .6 || it.si !== ctx.si) { this.show(e, 0); if (it.g) it.g.style.display = 'none'; continue; }
      const o = inOut(t, t0, t1);
      switch (it.k) {
        case 'headline': this.show(e, 1 - prog(t, t1 - .5, .5)); this.rise(e, t, t0, 1.05, .16); left = Math.max(left, o); { const k = e.querySelector('.kick'); if (k) { k.style.opacity = prog(t, t0 + .75, .7, outCubic); k.style.transform = `translateY(${((1 - prog(t, t0 + .75, .7, outCubic)) * 18).toFixed(1)}px)`; } } break;
        case 'chapter': this.show(e, 1 - prog(t, t1 - .45, .45)); this.rise(e, t, t0 + .08, .95, .12); { const n = e.querySelector('.no'); const k = prog(t, t0, .7, outCubic); n.style.opacity = k; n.style.transform = `translateX(${((1 - k) * -26).toFixed(1)}px)`; } left = Math.max(left, o * .95); low = Math.max(low, o * .8); break;
        case 'key': this.show(e, 1 - prog(t, t1 - .4, .4)); this.rise(e, t, t0, .85); e.querySelector('.tick').style.transform = `scaleX(${prog(t, t0, .7, outCubic).toFixed(3)})`; if (a.pos === 'left') left = Math.max(left, o); else low = Math.max(low, o); break;
        case 'aha': this.show(e, 1 - prog(t, t1 - .5, .5)); this.rise(e, t, t0 + .25, 1.0, .14); { const l = e.querySelector('.lab'), k = prog(t, t0, .9, outCubic); l.style.opacity = k; l.style.letterSpacing = lerp(.62, .34, k).toFixed(3) + 'em'; l.querySelectorAll('i').forEach(i => i.style.transform = `scaleX(${k.toFixed(3)})`); } aha = Math.max(aha, inOut(t, t0 - .15, t1, .9, .6)); break;
        case 'num': { this.show(e, 1 - prog(t, t1 - .45, .45)); const k = prog(t, t0, a.dur || 1.5, x => 1 - Math.pow(1 - clamp01(x), 4)); const v = lerp(a.from || 0, a.value, k); e.querySelector('.v').textContent = (a.prefix || '') + v.toLocaleString('en-US', { minimumFractionDigits: a.dec || 0, maximumFractionDigits: a.dec || 0 }) + (a.suffix || ''); if (!it.z) { const q0 = e.querySelector('.v'), keep = q0.textContent; q0.textContent = (a.prefix || '') + a.value.toLocaleString('en-US', { minimumFractionDigits: a.dec || 0 }) + (a.suffix || ''); it.z = Math.min(1, (a.width || 900) / q0.scrollWidth); q0.style.fontSize = Math.round(250 * it.z) + 'px'; q0.textContent = keep; } const q = prog(t, t0, .8, outCubic); e.style.transform = `translateY(${((1 - q) * 30).toFixed(1)}px)`; e.style.opacity = Math.min(q, 1 - prog(t, t1 - .45, .45)); left = Math.max(left, o); break; }
        case 'label': {
          const p = ctx.anchor(a.on ?? a.at_id); const k = Math.min(prog(t, t0, .75, outCubic), 1 - prog(t, t1 - .4, .4)); if (!p || !p.ok) { this.show(e, 0); it.g.style.display = 'none'; break; }
          if (!this.show(e, k)) { it.g.style.display = 'none'; break; } if (!it.w) { it.w = e.offsetWidth; it.h = e.offsetHeight; }
          const side = a.side || (p.x < W * .5 ? 'l' : 'r'); const dx = a.dx ?? (side === 'r' ? 120 : -120), dy = a.dy ?? -110;
          let x = p.x + dx - (side === 'l' ? it.w : 0), y = p.y + dy - it.h / 2; x = clamp(x, this.tall ? 40 : 72, W - (this.tall ? 140 : 72) - it.w); y = clamp(y, this.tall ? 300 : 118, H - (this.tall ? 700 : 190) - it.h);
          for (const q of placed) if (x < q.x + q.w + 16 && x + it.w + 16 > q.x && y < q.y + q.h + 12 && y + it.h + 12 > q.y) y = p.y < q.py ? q.y - it.h - 14 : q.y + q.h + 14; placed.push({ x, y, w: it.w, h: it.h, py: p.y });
          e.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`; e.classList.toggle('L', side === 'l'); const ex = side === 'r' ? x - 14 : x + it.w + 14, ey = y + it.h / 2, g = it.g; g.style.display = ''; g.style.opacity = Math.min(1, k * 1.6); const [pa, c1, c2] = g.children; const kx = side === 'r' ? ex - 34 : ex + 34;
          const L = Math.hypot(kx - p.x, ey - p.y) + 34, d = `M${p.x.toFixed(1)} ${p.y.toFixed(1)} L${kx.toFixed(1)} ${ey.toFixed(1)} L${ex.toFixed(1)} ${ey.toFixed(1)}`; pa.setAttribute('d', d); pa.style.strokeDasharray = L; pa.style.strokeDashoffset = L * (1 - prog(t, t0 - .1, .6, smooth)); for (const c of [c1, c2]) { c.setAttribute('cx', p.x.toFixed(1)); c.setAttribute('cy', p.y.toFixed(1)); } break;
        }
        case 'talk': {
          const p = a.on ? ctx.anchor(a.on) : { x: W / 2, y: H / 2, ok: true }; const k = Math.min(prog(t, t0, .55, outCubic), 1 - prog(t, t1 - .35, .35)); if (!p || !this.show(e, k)) break; if (!it.w) { it.w = e.offsetWidth; it.h = e.offsetHeight; }
          const sd = a.tail; const x = clamp(sd === 'left' ? p.x + (a.dx ?? 70) : sd === 'right' ? p.x - it.w - (a.dx ?? 70) : p.x + (a.dx ?? 0) - it.w * (a.ax ?? .5), this.tall ? 40 : 72, W - (this.tall ? 140 : 72) - it.w), y = clamp(sd ? p.y - it.h / 2 + (a.dy ?? 0) : p.y + (a.dy ?? -40) - it.h, this.tall ? 300 : 118, H - (this.tall ? 700 : 170) - it.h); if (sd) e.classList.add('t' + sd[0]); e.style.transform = `translate(${x.toFixed(1)}px,${(y + (1 - k) * 22).toFixed(1)}px)`; e.style.setProperty('--tx', clamp(p.x - x, 34, it.w - 34).toFixed(0) + 'px'); break;
        }
        case 'quiz': {      // question, options one by one, three second countdown, then the right one lights up
          const rv = a.revealT ?? t1 - 1.2, cd = Math.max(t0 + 1.2, rv - 3.0); this.show(e, Math.min(prog(t, t0, .5, outCubic), 1 - prog(t, t1 - .45, .45))); const l = e.querySelector('.lab'); l.style.opacity = prog(t, t0, .6, outCubic); const q = e.querySelector('.q'), kq = prog(t, t0 + .15, .7, outCubic); q.style.opacity = kq; q.style.transform = `translateY(${((1 - kq) * 26).toFixed(1)}px)`; const dn = prog(t, rv, .45, outCubic);
          [...e.querySelectorAll('.o')].forEach((o, i) => { const ko = prog(t, t0 + .7 + i * .28, .6, outCubic), good = i === a.answer; o.style.opacity = (ko * (good ? 1 : 1 - .68 * dn)).toFixed(3); o.style.transform = `translateY(${((1 - ko) * 34).toFixed(1)}px) scale(${(1 + (good ? .06 : -.03) * dn).toFixed(4)})`; o.classList.toggle('good', good && t >= rv); });
          const r = e.querySelector('.ring'), left = clamp(rv - t, 0, 3), on = Math.min(prog(t, cd, .3), 1 - prog(t, rv - .05, .2)); r.style.opacity = on.toFixed(3); r.querySelector('.p').style.strokeDashoffset = (100 * (1 - left / 3)).toFixed(2); r.querySelector('text').textContent = Math.max(1, Math.ceil(left)); aha = Math.max(aha, inOut(t, t0 - .1, t1, .7, .6)); break; }
        case 'list': this.show(e, 1 - prog(t, t1 - .4, .4)); { const rows = [...e.children]; rows.forEach((r, i) => { const ti = a.times ? a.times[i] : t0 + i * .7; const q = prog(t, ti, .75, outCubic); r.style.opacity = q; r.style.transform = `translateX(${((1 - q) * -34).toFixed(1)}px)`; }); } left = Math.max(left, o); break;
        // a Short has its captions below the button, so there it comes in from above
        case 'sub': { const f = this.f, u = t - t0; this.show(e, Math.min(prog(u, 0, .5 * f, outCubic), 1 - prog(u, 5.5 * f, .5))); e.style.transform = `translate(-50%,${((1 - prog(u, 0, .6 * f, outCubic)) * (this.tall ? -40 : 60)).toFixed(1)}px)`; const c1 = 1.7 * f, c2 = 3.1 * f; e.classList.toggle('done', u >= c1); const btn = e.querySelector('.btn'), be = e.querySelector('.bell'), pt = e.querySelector('.ptr'); const pr = (c) => u >= c && u < c + .16 ? .94 : 1; btn.style.transform = `scale(${pr(c1)})`; const ring = u - c2; be.style.transform = `scale(${pr(c2)}) rotate(${ring > 0 ? (Math.sin(ring * 22) * 20 * Math.exp(-ring * 2.2)).toFixed(2) : 0}deg)`; be.classList.toggle('on', u >= c2); const m1 = smoother((u - .5 * f) / (1.0 * f)), m2 = smoother((u - 2.2 * f) / (.8 * f)), px = lerp(lerp(560, 170, m1), 366, m2), py = lerp(lerp(150, 58, m1), 58, m2); pt.style.transform = `translate(${px.toFixed(1)}px,${py.toFixed(1)}px) scale(${u >= c1 && u < c1 + .16 || u >= c2 && u < c2 + .16 ? .86 : 1})`; pt.style.opacity = Math.min(1, u * 2 / f, Math.max(0, (4.6 * f - u) * 2)); break; }
      }
    }
    for (const c of this.caps) {
      if (!this.show(c.e, t >= c.t0 && t < c.t1 ? 1 : 0)) continue; low = 1;
      c.e.style.transform = `translate(-50%,0) scale(${(.93 + .07 * prog(t, c.t0, .16, outCubic)).toFixed(4)})`;
      [...c.e.children].forEach((s, i) => { const w = c.w[i], n = c.w[i + 1]; s.className = t >= w[1] - .02 && t < (n ? n[1] - .02 : w[2] + .5) ? 'on' : ''; });
    }
    if (this.tall) left = Math.max(left, .6);
    this.show(this.scrim, low * .96); this.show(this.scrimL, left * .9 * (ctx.scrim ?? 1)); this.show(this.glow, aha);
    const dk = sc && sc.title && t > sc.start + 3.0 ? prog(t, sc.start + 3.0, .7, outCubic) * (1 - prog(t, sc.end - .5, .4)) : 0; if (this.show(this.dock, dk * .8)) { const tx = sc.title.replace(/\n/g, ' ').replace(/\*\*/g, ''); if (this.dock.textContent !== tx) this.dock.textContent = tx; }
    const cr = ctx.credit; if (this.show(this.credit, cr ? inOut(t, sc.start + .4, sc.end - .1, .8, .4) * .82 : 0) && this.credit.textContent !== cr) this.credit.textContent = cr;
    this.show(this.bar, prog(t, .6, 1)); S.scenes.forEach((x, i) => { this.fill[i].style.transform = `scaleX(${clamp01((t - x.start) / (x.end - x.start)).toFixed(4)})`; });
    return { aha };
  }
}
