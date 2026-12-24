// Toy-town kit: original round "peg people", props and lights for 3D stories. Everything is built from code.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
export { THREE };
export const W = 1080, H = 1920;
export const R = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true, canvas: document.getElementById('c') });
R.setSize(W, H, false); R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.12;
let seed = 7; export const rnd = (a = 0, b = 1) => { seed = (seed * 16807) % 2147483647; return a + (b - a) * (seed / 2147483647); };
const mc = {};
export const mat = (c, o = {}) => { const k = c + JSON.stringify(o); return mc[k] ??= new THREE.MeshLambertMaterial({ color: c, ...o }); };
export const lit = (c, i = 1) => mat(c, { emissive: c, emissiveIntensity: i });
const sh = (m) => { m.castShadow = m.receiveShadow = true; return m; };
export const put = (p, m, x = 0, y = 0, z = 0) => { m.position.set(x, y, z); p.add(m); return m; };
export const box = (w, h, d, c, r = .04) => sh(new THREE.Mesh(r ? new RoundedBoxGeometry(w, h, d, 3, Math.min(r, w / 2.01, h / 2.01, d / 2.01)) : new THREE.BoxGeometry(w, h, d), typeof c === 'object' ? c : mat(c)));
export const cyl = (a, b, h, c, n = 24) => sh(new THREE.Mesh(new THREE.CylinderGeometry(a, b, h, n), typeof c === 'object' ? c : mat(c)));
export const sph = (r, c, n = 20) => sh(new THREE.Mesh(new THREE.SphereGeometry(r, n, n * .7 | 0), typeof c === 'object' ? c : mat(c)));
export const cap = (r, l, c) => sh(new THREE.Mesh(new THREE.CapsuleGeometry(r, l, 6, 14), typeof c === 'object' ? c : mat(c)));
export const grp = (p, x = 0, y = 0, z = 0) => { const g = new THREE.Group(); g.position.set(x, y, z); p && p.add(g); return g; };
export const cv = (w, h, f) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; };
export const sign = (txt, w, h, bg, fg, font = 'Slab') => { const t = cv(1024, 1024 * h / w | 0, (g, a, b) => { g.fillStyle = bg; g.fillRect(0, 0, a, b); g.fillStyle = fg; let s = b * .7; g.font = `${s}px ${font}`; while (g.measureText(txt).width > a * .88) { s *= .95; g.font = `${s}px ${font}`; } g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, a / 2, b * .54); }); return new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: t, toneMapped: false })); };
export const sky = (s, a, b, c) => { s.background = cv(16, 512, (g, w, h) => { const q = g.createLinearGradient(0, 0, 0, h); q.addColorStop(0, a); q.addColorStop(.6, b); q.addColorStop(1, c ?? b); g.fillStyle = q; g.fillRect(0, 0, w, h); }); };
const gt = cv(128, 128, (g) => { const q = g.createRadialGradient(64, 64, 0, 64, 64, 64); q.addColorStop(0, 'rgba(255,255,255,1)'); q.addColorStop(.25, 'rgba(255,255,255,.45)'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(0, 0, 128, 128); });
export const halo = (c, s, o = .8) => { const p = new THREE.Sprite(new THREE.SpriteMaterial({ toneMapped: false, map: gt, color: c, transparent: true, opacity: o, blending: THREE.AdditiveBlending, depthWrite: false })); p.scale.set(s, s, 1); return p; };
export const sun = (s, c, i, x, y, z, span = 7, tx = 0, ty = 0, tz = 0) => { const l = new THREE.DirectionalLight(c, i); l.position.set(x, y, z); l.target.position.set(tx, ty, tz); l.castShadow = true; l.shadow.mapSize.set(2048, 2048); Object.assign(l.shadow.camera, { left: -span, right: span, top: span, bottom: -span, near: .5, far: 60 }); l.shadow.bias = -.0006; l.shadow.normalBias = .03; l.shadow.radius = 4; s.add(l, l.target); return l; };
export const hemi = (s, a, b, i) => { const l = new THREE.HemisphereLight(a, b, i); s.add(l); return l; };
export const lamp = (s, c, i, x, y, z, d = 9) => { const l = new THREE.PointLight(c, i, d, 1.6); l.position.set(x, y, z); s.add(l); return l; };
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)); export const P = (t, a, b) => clamp((t - a) / (b - a)); export const ease = (x) => { x = clamp(x); return x * x * (3 - 2 * x); }; export const mix = (a, b, k) => a + (b - a) * k;

export class Person {
  constructor(p, o = {}) {
    o = { skin: '#e2a57c', hair: '#3a241b', style: 'short', top: '#4d78a8', legs: '#2d3a52', shoe: '#2a2020', s: 1, ...o }; this.o = o; const g = this.g = grp(p); g.scale.setScalar(o.s);
    this.L = [-1, 1].map((d) => { const l = grp(g, d * .15, .55, 0); put(l, cap(.105, .34, o.legs), 0, -.24, 0); put(l, box(.2, .13, .34, o.shoe, .06), 0, -.48, .05); return l; });
    const b = this.b = grp(g, 0, .55, 0); put(b, cyl(.235, .355, .74, o.top, 28), 0, .37, 0); const top = put(b, sph(.235, o.top), 0, .74, 0); top.scale.y = .55; const bt = put(b, sph(.355, o.top), 0, .02, 0); bt.scale.y = .28;
    if (o.skirt) put(b, cyl(.36, .47, .34, o.skirt, 28), 0, -.06, 0); if (o.apron) put(b, box(.34, .5, .06, o.apron, .03), 0, .26, .31).rotation.x = -.16; if (o.coat) { put(b, box(.05, .66, .03, '#c9d6da', .01), 0, .36, .31).rotation.x = -.16; put(b, box(.1, .04, .03, '#c84a3e', .01), .15, .5, .27); } if (o.scarf) { const s = put(b, new THREE.Mesh(new THREE.TorusGeometry(.2, .075, 10, 24), mat(o.scarf)), 0, .8, 0); s.rotation.x = Math.PI / 2; } if (o.stripe) for (const y of [.18, .4]) put(b, cyl(.355 - y * .16 + .004, .355 - y * .16 + .012, .07, o.stripe, 28), 0, y, 0);
    this.A = [-1, 1].map((d) => { const a = grp(b, d * .27, .68, 0); put(a, cap(.083, .36, o.sleeve ?? o.top), 0, -.22, 0); this['h' + (d < 0 ? 'L' : 'R')] = put(a, sph(.1, o.skin), 0, -.47, 0); a.rotation.z = d * .16; return a; });
    const h = this.h = grp(b, 0, .82, 0); this.hy = .30; const H = grp(h, 0, .3, 0); put(H, box(.62, .58, .56, o.skin, .23));
    for (const d of [-1, 1]) put(H, sph(.07, o.skin), d * .31, -.02, 0); put(H, sph(.045, o.skin), 0, -.04, .29);
    const c = o.hair, st = o.style;
    if (st !== 'bald') { put(H, box(.67, .27, .62, c, .13), 0, .22, -.02); put(H, box(.66, .42, .2, c, .1), 0, .06, -.24); }
    if (st === 'boy') for (const [x, y, z, r] of [[-.16, .33, .17, .13], [.03, .37, .16, .15], [.2, .33, .12, .12], [.0, .4, -.05, .15]]) put(H, sph(r, c), x, y, z);
    if (st === 'bun') { put(H, sph(.19, c), 0, .42, -.2); for (const d of [-1, 1]) put(H, box(.1, .4, .2, c, .05), d * .31, .04, -.05); put(H, box(.42, .12, .1, c, .05), -.08, .22, .27).rotation.z = .2; }
    if (st === 'tails') { for (const d of [-1, 1]) { put(H, sph(.15, c), d * .4, .12, -.08); put(H, sph(.11, c), d * .47, -.08, -.08); } put(H, box(.42, .12, .1, c, .05), 0, .23, .27); }
    if (st === 'bob') for (const d of [-1, 1]) put(H, box(.12, .5, .4, c, .06), d * .31, -.02, -.06);
    if (st === 'bald') { for (const d of [-1, 1]) put(H, box(.1, .26, .34, c, .05), d * .31, .03, -.06); put(H, box(.6, .24, .14, c, .07), 0, .0, -.26); }
    if (o.beard) { put(H, box(.5, .3, .2, o.beard, .1), 0, -.24, .2); put(H, box(.28, .08, .1, o.beard, .04), 0, -.09, .3); }
    if (o.hat) { put(H, cyl(.3, .3, .42, o.hat), 0, .52, 0); put(H, cyl(.46, .46, .05, o.hat), 0, .32, 0); put(H, cyl(.305, .305, .09, o.band ?? '#c9a23c'), 0, .39, 0); }
    if (o.glasses) for (const d of [-1, 1]) { put(H, new THREE.Mesh(new THREE.TorusGeometry(.095, .014, 8, 24), mat('#c9a23c')), d * .125, .04, .315); }
    this.fc = document.createElement('canvas'); this.fc.width = this.fc.height = 320; this.ft = new THREE.CanvasTexture(this.fc); this.ft.colorSpace = THREE.SRGBColorSpace; this.ft.anisotropy = 4;
    const f = new THREE.Mesh(new THREE.PlaneGeometry(.6, .6), new THREE.MeshLambertMaterial({ map: this.ft, transparent: true, depthWrite: false })); f.receiveShadow = true; put(H, f, 0, -.01, .2835); this.face('calm');
    this.ph = rnd(0, 9);
  }
  // mood: calm smile happy sad worry shock sick blank ; talk 0..1 ; tears 0..1
  face(mood = 'calm', talk = 0, blink = false, tears = 0, look = 0) {
    this.fa = [mood, talk, blink, tears, look]; const T = Math.round(talk * 3), q = Math.round(tears * 10), lk = Math.round(look * 6), k = [mood, T, blink, q, lk].join(); if (k === this.fk) return; this.fk = k;
    const g = this.fc.getContext('2d'); g.clearRect(0, 0, 320, 320); const ink = '#24171a', wide = mood === 'shock' ? 1.3 : 1, ey = 140;
    for (const d of [-1, 1]) {
      const x = 160 + d * 58;
      if (blink || mood === 'happy') { g.strokeStyle = ink; g.lineWidth = 9; g.lineCap = 'round'; g.beginPath(); if (mood === 'happy') g.arc(x, ey + 10, 20, Math.PI * 1.1, Math.PI * 1.9); else g.arc(x, ey - 6, 20, Math.PI * .15, Math.PI * .85); g.stroke(); }
      else { g.fillStyle = '#fff'; g.beginPath(); g.ellipse(x, ey, 27 * wide, 33 * wide, 0, 0, 7); g.fill(); const low = mood === 'sick' || mood === 'blank'; g.fillStyle = mood === 'blank' ? '#8b93a0' : ink; g.beginPath(); g.ellipse(x + lk * 2.4, ey + 3, 15, 20, 0, 0, 7); g.fill(); if (mood !== 'blank') { g.fillStyle = '#fff'; g.beginPath(); g.arc(x + 6 + lk * 2.4, ey - 5, 5.5, 0, 7); g.fill(); } if (low) { const sl = mood === 'sick' ? 9 : 0; g.fillStyle = this.o.skin; g.beginPath(); g.moveTo(x - d * 38, ey - 60); g.lineTo(x + d * 38, ey - 60); g.lineTo(x + d * 38, ey - 10 + sl); g.lineTo(x - d * 38, ey - 12 - sl); g.fill(); g.strokeStyle = ink; g.lineWidth = 6; g.beginPath(); g.moveTo(x - d * 28, ey - 12 - sl * .8); g.lineTo(x + d * 28, ey - 10 + sl * .8); g.stroke(); } }
      g.strokeStyle = this.gb ?? this.o.brow ?? this.o.hair; g.lineWidth = 11; g.lineCap = 'round'; const tl = { sad: 11, worry: 13, sick: 9, shock: 5, calm: -1, smile: 0, happy: 0, blank: 0, angry: -14 }[mood] ?? 0, up = { shock: -16, happy: -6, worry: -5 }[mood] ?? 0; g.beginPath(); g.moveTo(x - d * 24, ey - 48 + up - tl); g.lineTo(x + d * 24, ey - 48 + up + tl * .7); g.stroke();
      if (q) { g.fillStyle = 'rgba(140,205,255,.92)'; const L = 14 + 78 * tears; g.beginPath(); g.roundRect(x + d * 6 - 6, ey + 32, 12, L, 6); g.fill(); g.beginPath(); g.arc(x + d * 6, ey + 32 + L, 9, 0, 7); g.fill(); }
      if (mood === 'happy' || mood === 'smile') { g.fillStyle = this.gf ? 'rgba(90,96,106,.25)' : 'rgba(235,90,90,.28)'; g.beginPath(); g.ellipse(x + d * 26, ey + 52, 20, 13, 0, 0, 7); g.fill(); }
    }
    const my = 232; g.strokeStyle = ink; g.lineWidth = 9; g.lineCap = 'round';
    if (T) { g.fillStyle = this.gf ? '#3a3d44' : '#6b2230'; g.beginPath(); g.ellipse(160, my, 25 + (mood === 'happy' || mood === 'smile' ? 10 : 0), 6 + T * 8, 0, 0, 7); g.fill(); if (T > 1) { g.fillStyle = this.gf ? '#8a8f98' : '#e88b8b'; g.beginPath(); g.ellipse(160, my + T * 5, 14, T * 3, 0, 0, 7); g.fill(); } }
    else { g.beginPath(); if (mood === 'smile' || mood === 'happy') g.arc(160, my - 22, 36, Math.PI * .2, Math.PI * .8); else if (mood === 'sad' || mood === 'worry' || mood === 'sick' || mood === 'angry') g.arc(160, my + 32, 32, Math.PI * 1.25, Math.PI * 1.75); else if (mood === 'shock') { g.ellipse(160, my, 13, 18, 0, 0, 7); } else { g.moveTo(140, my); g.lineTo(180, my); } g.stroke(); }
    this.ft.needsUpdate = true;
  }
  act(t, mood, o = {}) { const b = ((t * .31 + this.ph) % 1) < .035; this.face(mood, o.talk ?? 0, b && mood !== 'happy', o.tears ?? 0, o.look ?? 0); const br = Math.sin(t * 2 + this.ph) * .008; this.b.scale.y = 1 + br; this.h.rotation.set(o.nod ?? Math.sin(t * 1.1 + this.ph) * .03, o.turn ?? 0, o.tilt ?? Math.sin(t * .8 + this.ph) * .03); return this; }
  arms(l = 0, r = l, zl = .16, zr = zl) { this.A[0].rotation.set(-l, 0, -zl); this.A[1].rotation.set(-r, 0, zr); return this; }
  walk(t, k = 1, sp = 8) { const s = Math.sin(t * sp) * .7 * k; this.L[0].rotation.x = s; this.L[1].rotation.x = -s; this.A[0].rotation.x = -s * .9; this.A[1].rotation.x = s * .9; this.b.position.y = .55 + Math.abs(Math.cos(t * sp)) * .035 * k; return this; }
  // fade parts of a figure to stone grey: dye() once after adding props, then grey({ shoe, legs, top, hair, skin, hat, all }) with 0..1 in every frame
  dye() {
    const o = this.o, hx = (c) => c && new THREE.Color(c).getHex(), M = new Map(), of = {}; for (const [k, cs] of Object.entries({ hat: [o.hat, o.band], legs: [o.legs, o.skirt, o.apron], shoe: [o.shoe], top: [o.top, o.sleeve, o.stripe, o.scarf], hair: [o.hair, o.beard], skin: [o.skin] })) for (const c of cs) if (c) of[hx(c)] = k;
    this.mt = []; this.g.traverse((m) => { if (!m.isMesh || !m.material.color || m.material.map) return; if (!M.has(m.material)) { const q = m.material.clone(), c = q.color, l = .1 + .62 * (.2126 * c.r + .7152 * c.g + .0722 * c.b); q.c0 = c.clone(); q.c1 = new THREE.Color(l * .82, l * .92, l * 1.08); q.part = m.userData.part ?? of[c.getHex()] ?? 'hat'; M.set(m.material, q); this.mt.push(q); } m.material = M.get(m.material); }); return this;
  }
  grey(k = {}) { for (const q of this.mt) q.color.lerpColors(q.c0, q.c1, clamp(k[q.part] ?? k.all ?? 0)); const h = (k.hair ?? k.all ?? 0) > .5 ? '#5f646c' : null, f = k.skin ?? k.all ?? 0; if (h !== this.gb || (f > .5) !== this.gf) { this.gb = h; this.gf = f > .5; this.fk = ''; this.face(...this.fa); } return this; }
  sit() { for (const l of this.L) l.rotation.x = -Math.PI / 2; return this; }
  at(x, y, z, ry = 0) { this.g.position.set(x, y, z); this.g.rotation.y = ry; return this; }
}
export const jar = (p, c, s = 1, icon) => {
  const g = grp(p); g.scale.setScalar(s); const gl = new THREE.Mesh(new THREE.CylinderGeometry(.3, .3, .62, 28), new THREE.MeshPhongMaterial({ color: '#dff3ff', transparent: true, opacity: .2, shininess: 120, specular: '#ffffff', depthWrite: false })); put(g, gl, 0, .32, 0); put(g, cyl(.27, .27, .12, '#8a5a38'), 0, .68, 0); put(g, cyl(.31, .31, .04, '#cfe6ee'), 0, .02, 0);
  g.core = put(g, icon ?? new THREE.Mesh(new THREE.SphereGeometry(.17, 18, 12), new THREE.MeshBasicMaterial({ color: c, toneMapped: false })), 0, .3, 0); g.halo = put(g, halo(c, 1.5, .95), 0, .32, 0); g.lid = g.children[1]; return g;
};
export const icons = {
  heart: (c) => { const s = new THREE.Shape(); s.moveTo(0, -.18); s.bezierCurveTo(-.3, .03, -.2, .24, 0, .1); s.bezierCurveTo(.2, .24, .3, .03, 0, -.18); return new THREE.Mesh(new THREE.ExtrudeGeometry(s, { depth: .07, bevelEnabled: true, bevelSize: .015, bevelThickness: .015 }), new THREE.MeshBasicMaterial({ color: c, toneMapped: false })); },
  ring: (c) => { const g = new THREE.Group(); g.add(new THREE.Mesh(new THREE.TorusGeometry(.13, .03, 12, 30), new THREE.MeshBasicMaterial({ color: c, toneMapped: false }))); const d = new THREE.Mesh(new THREE.OctahedronGeometry(.07), new THREE.MeshBasicMaterial({ color: '#ffffff' })); d.position.y = .19; g.add(d); return g; },
  wave: (c) => { const g = new THREE.Group(); for (let k = 0; k < 3; k++) { const pts = []; for (let i = 0; i <= 20; i++) pts.push(new THREE.Vector3(-.19 + i * .019, Math.sin(i * .63) * .035 - .1 + k * .1, 0)); g.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 24, .02, 8), new THREE.MeshBasicMaterial({ color: c, toneMapped: false }))); } return g; }
};
export const tree = (p, x, z, s = 1, c = '#4f8f4a', snow) => { const g = grp(p, x, 0, z); g.scale.setScalar(s); put(g, cyl(.12, .17, 1.1, '#6a4630'), 0, .55, 0); for (const [a, b, d, r] of [[0, 1.65, 0, .72], [.45, 1.4, .1, .5], [-.45, 1.45, -.1, .52], [0, 2.15, 0, .48]]) put(g, new THREE.Mesh(new THREE.IcosahedronGeometry(r, 2), mat(snow ? '#e8f1f6' : c)), a, b, d).castShadow = true; return g; };
export const house = (p, x, z, o = {}) => {
  o = { w: 2.6, h: 2.5, d: 2.4, wall: '#d8b48a', roof: '#9a4b3c', door: '#3d6a74', win: '#ffd98a', ...o }; const g = grp(p, x, 0, z); put(g, box(o.w, o.h, o.d, o.wall, .05), 0, o.h / 2, 0);
  const s = new THREE.Shape(); s.moveTo(-o.w / 2 - .22, 0); s.lineTo(0, o.w * .52); s.lineTo(o.w / 2 + .22, 0); const r = put(g, new THREE.Mesh(new THREE.ExtrudeGeometry(s, { depth: o.d + .4, bevelEnabled: false }), mat(o.snow ? '#eef5f9' : o.roof)), 0, o.h, -o.d / 2 - .2); r.castShadow = true; r.receiveShadow = true; put(g, box(.32, .9, .32, '#7c4a3c'), o.w * .28, o.h + o.w * .4, -.3);
  const f = o.d / 2 + .01, win = (a, b, w = .55, h = .62) => { put(g, box(w + .16, h + .16, .08, '#f3ead8', .02), a, b, f); put(g, box(w, h, .1, lit(o.win, .75), .01), a, b, f + .01); put(g, box(.05, h, .12, '#f3ead8', 0), a, b, f + .01); put(g, box(w, .05, .12, '#f3ead8', 0), a, b, f + .01); };
  if (!o.shop) { win(-o.w * .26, o.h * .72); win(o.w * .26, o.h * .72); win(o.w * .26, o.h * .3); put(g, box(.62, 1.15, .1, '#f3ead8', .02), -o.w * .24, .58, f); put(g, box(.5, 1.05, .12, o.door, .03), -o.w * .24, .54, f + .01); put(g, sph(.035, '#e8c25a'), -o.w * .24 + .17, .52, f + .09); }
  return g;
};
export const flakes = (p, n, c, area, size = .06) => { const g = new THREE.BufferGeometry(), a = new Float32Array(n * 3); for (let i = 0; i < n; i++) { a[i * 3] = rnd(-area, area); a[i * 3 + 1] = rnd(0, 7); a[i * 3 + 2] = rnd(-area, area); } g.setAttribute('position', new THREE.BufferAttribute(a, 3)); const m = new THREE.Points(g, new THREE.PointsMaterial({ color: c, size, map: gt, transparent: true, depthWrite: false, opacity: .95 })); m.base = a.slice(); m.fall = (t, v, dx = 0) => { for (let i = 0; i < n; i++) { a[i * 3 + 1] = ((m.base[i * 3 + 1] - t * v * (1 + (i % 5) * .12)) % 7 + 7) % 7; a[i * 3] = m.base[i * 3] + Math.sin(t * .9 + i) * dx; } g.attributes.position.needsUpdate = true; }; m.frustumCulled = false; p.add(m); return m; };
export const cam = new THREE.PerspectiveCamera(34, W / H, .1, 90);
// a move from one camera position to another: from [x,y,z, tx,ty,tz, fov] to the same
export const shot = (t, a, b, A, B = A, lin = false) => { const k = lin ? P(t, a, b) : ease(P(t, a, b)), m = A.map((v, i) => mix(v, B[i] ?? v, k)); const z = shot.back; cam.position.set(m[3] + (m[0] - m[3]) * z + Math.sin(t * .9) * .012, m[4] + (m[1] - m[4]) * z + Math.sin(t * 1.3) * .01, m[5] + (m[2] - m[5]) * z); cam.fov = m[6] ?? 34; cam.updateProjectionMatrix(); cam.lookAt(m[3], m[4], m[5]); };
shot.back = 1.38; // portrait frames are narrow: every camera stands this much further back
export const shake = (t, t0, k = .05, d = 6) => { if (t < t0) return; const e = k * Math.exp(-(t - t0) * d); cam.position.x += Math.sin(t * 61) * e; cam.position.y += Math.sin(t * 73) * e; };
// camera around a point: [x, y, z, distance, turn in degrees (0 = from the front), height in degrees, angle]. Visible width is about .34 x distance.
export const orbit = (t, a, b, A, B = A, lin = false) => { const k = lin ? P(t, a, b) : ease(P(t, a, b)), m = [0, 1, 2, 3, 4, 5, 6].map((i) => mix(A[i] ?? 34, B[i] ?? A[i] ?? 34, k)), y = m[4] * Math.PI / 180, q = m[5] * Math.PI / 180; cam.position.set(m[0] + Math.sin(y) * Math.cos(q) * m[3] + Math.sin(t * .9) * .012, m[1] + Math.sin(q) * m[3] + Math.sin(t * 1.3) * .01, m[2] + Math.cos(y) * Math.cos(q) * m[3]); cam.fov = m[6]; cam.updateProjectionMatrix(); cam.lookAt(m[0], m[1], m[2]); };
// little balls of colour that fly off and vanish: b.at(t, start, x, y, z)
export const burst = (p, colors, n = 26, r = .055) => { const g = grp(p); g.visible = false; for (let i = 0; i < n; i++) { const m = put(g, new THREE.Mesh(new THREE.SphereGeometry(r * rnd(.6, 1.4), 10, 7), new THREE.MeshBasicMaterial({ color: colors[i % colors.length], toneMapped: false }))); const a = rnd(0, 6.3), u = rnd(.25, 1); m.v = [Math.cos(a) * u, rnd(.5, 1.7), Math.sin(a) * u * .7 + .25]; m.d = rnd(0, .22); m.l = rnd(.6, 1.15); } g.at = (t, t0, x, y, z, s = 1) => { g.visible = t > t0 && t < t0 + 1.4; if (!g.visible) return; g.position.set(x, y, z); for (const m of g.children) { const q = (t - t0 - m.d) / m.l; m.visible = q > 0 && q < 1; if (m.visible) { const e = 1 - (1 - q) * (1 - q); m.position.set(m.v[0] * e * s * .8, m.v[1] * e * s * .75, m.v[2] * e * s * .8); m.scale.setScalar(s * (1 - q * q)); } } }; return g; };
// low-poly water: w.wave(t, height of the waves); w.h(x, z) = height at a point
export const water = (p, size, seg, c, spec = '#9fc4e8') => { const g = new THREE.PlaneGeometry(size, size, seg, seg); g.rotateX(-Math.PI / 2); const m = put(p, new THREE.Mesh(g, new THREE.MeshPhongMaterial({ color: c, specular: spec, shininess: 60, flatShading: true }))); m.receiveShadow = true; const a = g.attributes.position; let T = 0, A = .1; m.h = (x, z) => A * (Math.sin(x * .9 + T * 1.7) + .7 * Math.sin(z * 1.2 - T * 1.3 + x * .4) + .45 * Math.sin(x * 2.1 - z * 1.7 + T * 2.6)); m.wave = (t, k) => { T = t; A = k; for (let i = 0; i < a.count; i++) a.setY(i, m.h(a.getX(i), a.getZ(i))); a.needsUpdate = true; }; m.frustumCulled = false; return m; };
export const downpour = (p, n, area, h = 9, c = '#b9d2f0') => { const o = [...Array(n)].map(() => [rnd(-area, area), rnd(0, h), rnd(-area, area), rnd(.8, 1.3)]), a = new Float32Array(n * 6), g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(a, 3)); const m = new THREE.LineSegments(g, new THREE.LineBasicMaterial({ color: c, transparent: true, opacity: .5 })); m.frustumCulled = false; m.fall = (t, v = 11, dx = .12) => { o.forEach((q, i) => { const y = ((q[1] - t * v * q[3]) % h + h) % h; a.set([q[0] + y * dx, y, q[2], q[0] + (y + .34) * dx, y + .34, q[2]], i * 6); }); g.attributes.position.needsUpdate = true; }; p.add(m); return m; };
export const rainbow = (p, r = 9, w = .42) => { const g = grp(p); ['#ff5a4e', '#ff9a3c', '#ffd84a', '#4cc96a', '#3fa7f0', '#8a5fe0'].forEach((c, i) => put(g, new THREE.Mesh(new THREE.TorusGeometry(r - i * w, w * .52, 8, 70, Math.PI), new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: .8, fog: false, toneMapped: false })))); return g; };
export const bunting = (p, x0, y0, z0, x1, y1, z1, n = 11, cs = ['#ff5a4e', '#ffd23f', '#2fae66', '#2f9be0', '#ff6fae', '#8a5fe0']) => { const g = grp(p); for (let i = 0; i < n; i++) { const k = (i + .5) / n, s = new THREE.Shape(); s.moveTo(-.13, 0); s.lineTo(.13, 0); s.lineTo(0, -.3); const m = put(g, new THREE.Mesh(new THREE.ShapeGeometry(s), new THREE.MeshLambertMaterial({ color: cs[i % cs.length], side: THREE.DoubleSide })), mix(x0, x1, k), mix(y0, y1, k) - Math.sin(k * Math.PI) * .45, mix(z0, z1, k)); m.rotation.y = Math.atan2(-(z1 - z0), x1 - x0); } return g; };
