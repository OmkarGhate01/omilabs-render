import * as THREE from 'three';
const V = new URLSearchParams(location.search).get('v') || 'traffic';
const DUR = 40, SPEED = 20;
let seed = {traffic: 7, cops: 11, beach: 23}[V];
const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

// ---------- config per variant
const CFG = {
  traffic: {title: ['DON\'T GET HIT!', 'RUSH HOUR', 'HARD MODE'],
    phases: [[13, 'ARROWS LIE NOW', 'do the opposite', 'lie'], [23.5, 'NO ARROWS!', 'trust your eyes', 'none'], [31, 'HEADLIGHTS ONLY', 'lights out', 'dark']],
    end: ['HOW MANY DID YOU DODGE?', 'comment your score 👇']},
  cops: {title: ['ESCAPE THE COPS!', '5 STARS', 'NO MERCY'],
    phases: [[12.5, 'ARROWS LIE NOW', 'do the opposite', 'lie'], [22.5, 'DOUBLE SPEED', 'they called backup', 'fast'], [31, 'SIRENS ONLY', 'lights out', 'dark']],
    end: ['DID THEY CATCH YOU?', 'be honest 👇']},
  beach: {title: ['DON\'T GET BONKED!', 'VICE BEACH', 'HARD MODE'],
    phases: [[13, 'ARROWS LIE NOW', 'do the opposite', 'lie'], [23.5, 'NO ARROWS!', 'trust nobody', 'none'], [31, 'SUNSET BLACKOUT', 'watch their eyes', 'dark']],
    end: ['HOW MANY DID YOU DODGE?', 'comment your score 👇']},
}[V];

// ---------- timeline
const EV = [];
{
  let t = 2.6; const P = CFG.phases; let last = '';
  while (t < DUR - 2.2) {
    let mode = 'normal';
    for (const p of P) if (t >= p[0]) mode = p[3];
    const inCard = P.some(p => t > p[0] - 0.6 && t < p[0] + 2.4);
    if (inCard) { t += 0.3; continue; }
    const types = ['L', 'R', 'D', 'J', 'L', 'R'];
    let ty; do { ty = types[Math.floor(rnd() * types.length)]; } while (ty === last && rnd() < 0.7);
    last = ty;
    EV.push({t: +t.toFixed(3), ty, mode});
    t += mode === 'fast' ? 0.62 + rnd() * 0.18 : 0.88 + rnd() * 0.36;
  }
}
window.EVENTS = {events: EV, phases: CFG.phases.map(p => p[0]), dur: DUR, v: V};

// ---------- renderer
const canvas = document.getElementById('c');
const R = new THREE.WebGLRenderer({canvas, antialias: true, preserveDrawingBuffer: true});
R.setPixelRatio(1.5); R.setSize(720, 1280, false);
R.outputColorSpace = THREE.SRGBColorSpace;
const scene = new THREE.Scene();
const cam = new THREE.PerspectiveCamera(72, 720 / 1280, 0.35, 400);
cam.position.set(0, 1.6, 0);

const mat = (c, o = {}) => new THREE.MeshStandardMaterial({color: c, roughness: .6, metalness: .1, ...o});
const emi = (c, k = 2) => new THREE.MeshStandardMaterial({color: c, emissive: c, emissiveIntensity: k});
const box = (w, h, d, m) => new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m);
function canvasTex(w, h, draw, rep) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); } t.anisotropy = 8; return t; }

// sky
const SKY = {traffic: ['#1a0b3d', '#6b2a8f', '#ff6a5a', '#ffb36b'], cops: ['#02030a', '#07102a', '#142050', '#2a1a40'], beach: ['#2f8fe8', '#5db4f5', '#a8dcff', '#e6f6ff']}[V];
const skyT = canvasTex(8, 512, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); SKY.forEach((c, i) => gr.addColorStop(i / 3, c)); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
const sky = new THREE.Mesh(new THREE.SphereGeometry(300, 32, 16), new THREE.MeshBasicMaterial({map: skyT, side: THREE.BackSide, fog: false}));
sky.rotation.x = 0; scene.add(sky);
const FOGC = {traffic: 0xff8a70, cops: 0x0a1230, beach: 0xcfeeff}[V];
scene.fog = new THREE.Fog(FOGC, 40, 170);
const hemi = new THREE.HemisphereLight(V === 'cops' ? 0x6677cc : 0xffffff, V === 'beach' ? 0xd9b77a : 0x332244, V === 'cops' ? 1.2 : 2.2);
scene.add(hemi);
const sun = new THREE.DirectionalLight(V === 'traffic' ? 0xffb080 : 0xffffff, V === 'cops' ? .4 : 2.2); sun.position.set(-5, 10, -8); scene.add(sun);
if (V !== 'beach') { window.SUN = new THREE.Mesh(new THREE.CircleGeometry(V === 'cops' ? 10 : 26, 48), new THREE.MeshBasicMaterial({color: V === 'cops' ? 0xdfe6ff : 0xffd080, fog: false})); SUN.position.set(V === 'cops' ? 40 : 0, V === 'cops' ? 70 : 18, -280); scene.add(SUN); }

// ground / road
const roadT = canvasTex(256, 256, (g, w, h) => {
  if (V === 'beach') { g.fillStyle = '#b07a4a'; g.fillRect(0, 0, w, h); for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? '#a06c3e' : '#bb865a'; g.fillRect(0, i * 32, w, 30); g.fillStyle = '#5a3a1e'; g.fillRect(0, i * 32 + 30, w, 2); } }
  else { g.fillStyle = V === 'cops' ? '#15161c' : '#2a2530'; g.fillRect(0, 0, w, h); for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(255,255,255,${rnd() * .05})`; g.fillRect(rnd() * w, rnd() * h, 2, 2); } g.fillStyle = '#ffd84a'; g.fillRect(w / 2 - 3, 0, 6, h * .55); g.fillStyle = '#eee'; g.fillRect(8, 0, 5, h); g.fillRect(w - 13, 0, 5, h); }
}, [1, 30]);
const road = new THREE.Mesh(new THREE.PlaneGeometry(10, 400), mat(0xffffff, {map: roadT, roughness: V === 'cops' ? .25 : .8, metalness: V === 'cops' ? .5 : .05}));
road.rotation.x = -Math.PI / 2; road.position.z = -190; scene.add(road);
const sideT = canvasTex(64, 64, (g, w, h) => { g.fillStyle = V === 'beach' ? '#f1d9a6' : V === 'cops' ? '#2b2d36' : '#5a4a66'; g.fillRect(0, 0, w, h); for (let i = 0; i < 200; i++) { g.fillStyle = `rgba(0,0,0,${rnd() * .12})`; g.fillRect(rnd() * w, rnd() * h, 2, 2); } }, [60, 120]);
const side = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), mat(0xffffff, {map: sideT}));
side.rotation.x = -Math.PI / 2; side.position.set(0, -0.02, -190); scene.add(side);
let ocean;
if (V === 'beach') {
  const oT = canvasTex(128, 128, (g, w, h) => { g.fillStyle = '#1aa3d9'; g.fillRect(0, 0, w, h); for (let i = 0; i < 60; i++) { g.fillStyle = 'rgba(255,255,255,.45)'; g.fillRect(rnd() * w, rnd() * h, 18, 2); } }, [20, 60]);
  ocean = new THREE.Mesh(new THREE.PlaneGeometry(200, 400), mat(0xffffff, {map: oT, roughness: .2, metalness: .3}));
  ocean.rotation.x = -Math.PI / 2; ocean.position.set(-109, 0.05, -190); scene.add(ocean);
}

// ---------- scenery (scrolls)
const props = [];
function palm() { const g = new THREE.Group(); const tr = new THREE.Mesh(new THREE.CylinderGeometry(.18, .3, 7, 8), mat(0x7a5230)); tr.position.y = 3.5; tr.rotation.z = .08; g.add(tr); const lm = mat(V === 'traffic' ? 0x1f6b3a : 0x2f9a4a); for (let i = 0; i < 7; i++) { const l = new THREE.Mesh(new THREE.ConeGeometry(.5, 3.6, 4), lm); l.position.set(0, 7, 0); l.rotation.set(Math.PI / 2.6, i * Math.PI * 2 / 7, 0, 'YXZ'); l.translateY(1.6); g.add(l); } return g; }
function building(h) { const w = 6 + rnd() * 6; const winT = canvasTex(64, 128, (g, W, H) => { g.fillStyle = V === 'cops' ? '#0c0f1c' : '#2a1838'; g.fillRect(0, 0, W, H); for (let y = 4; y < H; y += 10) for (let x = 4; x < W; x += 10) { if (rnd() < (V === 'cops' ? .45 : .35)) { g.fillStyle = rnd() < .5 ? '#ffd27a' : (V === 'traffic' ? '#ff5fd2' : '#7ad7ff'); g.fillRect(x, y, 6, 6); } } }, [1, 1]);
  const m = new THREE.MeshStandardMaterial({map: winT, emissive: 0xffffff, emissiveMap: winT, emissiveIntensity: V === 'cops' ? 1.4 : .9}); const b = box(w, h, 8, m); b.position.y = h / 2; const g = new THREE.Group(); g.add(b);
  if (V === 'traffic' && rnd() < .6) { const n = box(w * .8, .4, .2, emi(rnd() < .5 ? 0xff2d9a : 0x22e6ff, 3)); n.position.set(0, h * .7, 4.1); g.add(n); } return g; }
function lamp() { const g = new THREE.Group(); const p = new THREE.Mesh(new THREE.CylinderGeometry(.08, .1, 6, 6), mat(0x333340)); p.position.y = 3; g.add(p); const a = box(1.4, .12, .12, mat(0x333340)); a.position.set(-.7, 6, 0); g.add(a); const bl = box(.5, .15, .3, emi(V === 'cops' ? 0xffe0a0 : 0xffc0f0, 3)); bl.position.set(-1.3, 5.9, 0); g.add(bl); return g; }
function hut() { const g = new THREE.Group(); const legs = mat(0xffffff); [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([x, z]) => { const l = box(.15, 3, .15, legs); l.position.set(x, 1.5, z); g.add(l); }); const cab = box(2.6, 1.8, 2.6, mat(0xff4a3a)); cab.position.y = 3.9; g.add(cab); const rf = box(3.2, .2, 3.2, mat(0xffffff)); rf.position.y = 4.9; g.add(rf); return g; }
for (let z = 0; z > -180; z -= 9) {
  for (const s of [-1, 1]) {
    let o;
    if (V === 'beach') { if (s < 0 && rnd() < .25) o = hut(); else if (s > 0 || rnd() < .5) o = palm(); }
    else if (V === 'traffic') o = (Math.abs(z) % 18 < 9) ? palm() : lamp();
    else o = lamp();
    if (o) { o.position.set(s * (6 + rnd() * .8), 0, z - rnd() * 3); if (o.children.length && s > 0 && V !== 'beach') o.scale.x = -1; scene.add(o); props.push({o, z0: o.position.z}); }
  }
}
if (V !== 'beach') for (let z = -10; z > -190; z -= 11) for (const s of [-1, 1]) { const b = building(10 + rnd() * 35); b.position.set(s * (16 + rnd() * 6), 0, z); scene.add(b); props.push({o: b, z0: z}); }
else for (let z = -10; z > -190; z -= 14) { const b = building(6 + rnd() * 10); b.children[0].material = mat([0xffd1dc, 0xbff3e8, 0xfff1b8, 0xd6e4ff][Math.floor(rnd() * 4)]); b.position.set(22 + rnd() * 6, 0, z); scene.add(b); props.push({o: b, z0: z}); }

// ---------- obstacles
function eyes(g, y, z, x0, col = 0xffffff) { for (const dx of [-.35, .35]) { const e = new THREE.Mesh(new THREE.SphereGeometry(.16, 12, 8), emi(col, 3)); e.position.set(x0 + dx, y, z); g.add(e); } }
function truck(col, police) {
  const g = new THREE.Group();
  const tr = box(2.6, 3.2, 7, mat(police ? 0x1d2a55 : col)); tr.position.set(0, 2.0, -2.8); g.add(tr);
  const st = box(2.62, .35, 7.02, emi(police ? 0xffffff : (V === 'traffic' ? 0x22e6ff : 0xffffff), police ? .6 : 2)); st.position.set(0, 2.1, -2.8); g.add(st);
  const cab = box(2.5, 2.4, 2.2, mat(police ? 0x111111 : 0xeeeeee)); cab.position.set(0, 1.6, 1.6); g.add(cab);
  const gl = box(2.2, .9, .05, mat(0x0a1a2a, {roughness: .1, metalness: .8})); gl.position.set(0, 2.2, 2.72); g.add(gl);
  for (const x of [-.8, .8]) { const h = box(.5, .25, .06, emi(0xfff4c0, 4)); h.position.set(x, .9, 2.73); g.add(h); }
  for (const [x, z] of [[-1.3, 1.6], [1.3, 1.6], [-1.3, -1], [1.3, -1], [-1.3, -4.5], [1.3, -4.5]]) { const w = new THREE.Mesh(new THREE.CylinderGeometry(.5, .5, .35, 14), mat(0x111111)); w.rotation.z = Math.PI / 2; w.position.set(x, .5, z); g.add(w); }
  if (police) { const lb = new THREE.Group(); const r = box(.9, .22, .4, emi(0xff1a1a, 4)); r.position.x = -.5; const b = box(.9, .22, .4, emi(0x1a4dff, 4)); b.position.x = .5; lb.add(r, b); lb.position.set(0, 2.95, 1.6); g.add(lb); g.userData.lb = [r, b]; }
  return g;
}
function ball(r) { const g = new THREE.Group(); const t = canvasTex(256, 128, (c, w, h) => { const cols = ['#ff3b3b', '#ffffff', '#ffd21f', '#ffffff', '#2f7bff', '#ffffff']; cols.forEach((cc, i) => { c.fillStyle = cc; c.fillRect(i * w / 6, 0, w / 6 + 1, h); }); }); const s = new THREE.Mesh(new THREE.SphereGeometry(r, 32, 20), mat(0xffffff, {map: t, roughness: .35})); g.add(s); g.userData.spin = s; return g; }
function flamingo() { const g = new THREE.Group(); const m = mat(0xff5fa8, {roughness: .3}); const ring = new THREE.Mesh(new THREE.TorusGeometry(1.1, .45, 14, 28), m); ring.rotation.x = Math.PI / 2; ring.position.y = .45; g.add(ring); const neck = new THREE.Mesh(new THREE.CylinderGeometry(.22, .3, 2.2, 10), m); neck.position.set(0, 1.5, -1.0); g.add(neck); const head = new THREE.Mesh(new THREE.SphereGeometry(.45, 16, 12), m); head.position.set(0, 2.7, -.8); g.add(head); const bk = new THREE.Mesh(new THREE.ConeGeometry(.15, .5, 8), mat(0x222222)); bk.rotation.x = Math.PI / 2; bk.position.set(0, 2.6, -.3); g.add(bk); eyes(g, 2.85, -.45, 0, 0xffe24a); return g; }
function makeObs(ty, mode) {
  const g = new THREE.Group();
  if (ty === 'L' || ty === 'R') {
    const s = ty === 'L' ? 1 : -1; // obstacle on the opposite side of the move
    if (V === 'beach') { const b = ball(1.75); b.position.set(s * 1.3, 1.75, 0); g.add(b); eyes(g, 2.3, 1.62, s * 1.3, 0xffe24a); g.userData.balls = [b]; }
    else { const tk = truck([0xff2d6f, 0xffb020, 0x3cc3ff, 0x8a5cff][Math.floor(rnd() * 4)], V === 'cops'); tk.position.set(s * 1.25, 0, 0); g.add(tk); g.userData.lb = tk.userData.lb; }
  } else if (ty === 'D') {
    if (V === 'cops') { const h = new THREE.Group(); const body = new THREE.Mesh(new THREE.SphereGeometry(1.3, 20, 14), mat(0x1d2a55)); body.scale.set(1, .8, 1.5); h.add(body); const tail = box(.3, .3, 4, mat(0x1d2a55)); tail.position.z = -3; h.add(tail); const rot = box(9, .08, .35, mat(0x111111)); rot.position.y = 1.15; h.add(rot); h.userData.rot = rot; const sp = box(.5, .3, .3, emi(0xffffff, 5)); sp.position.set(0, -.9, 1.2); h.add(sp); const lr = box(.3, .2, .3, emi(0xff1a1a, 4)); lr.position.set(0, -.5, -1.6); h.add(lr); h.position.y = 2.6; g.add(h); g.userData.heli = h; }
    else if (V === 'beach') { const sb = new THREE.Mesh(new THREE.CapsuleGeometry(.5, 6, 6, 16), mat([0x20c4c4, 0xffd21f, 0xff5fa8][Math.floor(rnd() * 3)], {roughness: .3})); sb.rotation.z = Math.PI / 2; sb.scale.set(1, 1, .25); sb.position.y = 2.15; g.add(sb); eyes(g, 2.2, .2, 0, 0xffe24a); g.userData.sb = sb; }
    else { const sign = box(9, 1.1, .3, mat(0x111111)); sign.position.y = 2.35; g.add(sign); const t = canvasTex(512, 64, (c, w, h) => { c.fillStyle = '#ff2d6f'; c.fillRect(0, 0, w, h); c.fillStyle = '#fff'; c.font = 'bold 44px Arial Black'; c.textAlign = 'center'; c.fillText('LOW BRIDGE  ▼  DUCK', w / 2, 48); }); const face = new THREE.Mesh(new THREE.PlaneGeometry(8.6, .9), new THREE.MeshStandardMaterial({map: t, emissive: 0xffffff, emissiveMap: t, emissiveIntensity: 1.2})); face.position.set(0, 2.35, .16); g.add(face); for (const x of [-4.6, 4.6]) { const p = box(.3, 3, .3, mat(0x444444)); p.position.set(x, 1.5, 0); g.add(p); } }
  } else { // J low barrier
    if (V === 'beach') { for (let i = -2; i <= 2; i++) { const f = flamingo(); f.scale.setScalar(.45); f.position.set(i * 1.9, 0, 0); g.add(f); } }
    else { const t = canvasTex(256, 32, (c, w, h) => { for (let i = 0; i < 16; i++) { c.fillStyle = i % 2 ? '#fff' : (V === 'cops' ? '#1a4dff' : '#ff3030'); c.beginPath(); c.moveTo(i * 16, 0); c.lineTo(i * 16 + 16, 0); c.lineTo(i * 16, h); c.lineTo(i * 16 - 16, h); c.fill(); } }); const bar = new THREE.Mesh(new THREE.BoxGeometry(9, .5, .2), new THREE.MeshStandardMaterial({map: t, emissive: 0xffffff, emissiveMap: t, emissiveIntensity: .35})); bar.position.y = 1.05; g.add(bar); for (const x of [-3.5, 0, 3.5]) { const l = box(.15, 1.1, .15, mat(0xdddddd)); l.position.set(x, .55, 0); g.add(l); } for (const x of [-4.2, -1.6, 1.6, 4.2]) { const c = new THREE.Mesh(new THREE.ConeGeometry(.35, .9, 12), emi(0xff7a00, .6)); c.position.set(x, .45, .6); g.add(c); } if (V === 'cops') { const bl = box(.4, .2, .2, emi(0xff1a1a, 4)); bl.position.set(0, 1.4, 0); g.add(bl); g.userData.lb = [bl]; } }
  }
  g.position.z = -400; scene.add(g); return g;
}
const OBS = EV.map(e => ({...e, g: makeObs(e.ty, e.mode)}));

// ---------- UI
const $ = id => document.getElementById(id);
const ARW = {L: ['⬅', 'LEFT!', '#ff5fa8'], R: ['➡', 'RIGHT!', '#4fd5ff'], D: ['⬇', 'DUCK!', '#ffd21f'], J: ['⬆', 'JUMP!', '#7dff6a']};
const OPP = {L: 'R', R: 'L', D: 'J', J: 'D'};
$('title').querySelector('.t1').textContent = CFG.title[0];
$('title').querySelector('.t2').textContent = CFG.title[1];
$('title').querySelector('.t3').textContent = CFG.title[2];
$('end').querySelector('.a').textContent = CFG.end[0];
$('end').querySelector('.b').textContent = CFG.end[1];

window.renderAt = function (t) {
  // mode state
  let mode = 'normal'; for (const p of CFG.phases) if (t >= p[0]) mode = p[3];
  const dark = mode === 'dark';
  scene.fog.color.set(dark ? 0x000000 : FOGC); scene.fog.near = dark ? 6 : 40; scene.fog.far = dark ? 60 : 170;
  sky.visible = !dark; if (window.SUN) SUN.visible = !dark; scene.background = dark ? new THREE.Color(0x000000) : null;
  hemi.intensity = dark ? .05 : (V === 'cops' ? 1.2 : 2.2); sun.intensity = dark ? 0 : (V === 'cops' ? .4 : 2.2);
  // scroll road/props
  const d = t * SPEED;
  roadT.offset.y = (d / 400 * 30) % 1; if (ocean) ocean.material.map.offset.y = (t * .03) % 1;
  for (const p of props) { let z = p.z0 + (d % 180); if (z > 5) z -= 180; p.o.position.z = z; }
  cam.position.x = Math.sin(t * 1.3) * .05; cam.position.y = 1.6 + Math.sin(t * 7) * .02; cam.rotation.z = Math.sin(t * .9) * .008;
  // obstacles
  let shake = 0, passed = 0, cue = null;
  for (const o of OBS) {
    const z = (t - o.t) * SPEED; // 0 at arrival
    o.g.visible = z > -175 && z < 6;
    o.g.position.z = z;
    if (o.g.userData.lb) o.g.userData.lb.forEach((m, i) => m.material.emissiveIntensity = ((Math.floor(t * 6) + i) % 2) ? 5 : .2);
    if (o.g.userData.heli) { o.g.userData.heli.userData.rot.rotation.y = t * 25; o.g.userData.heli.position.y = 2.6 + Math.sin(t * 3) * .08; }
    if (o.g.userData.balls) o.g.userData.balls.forEach(b => b.userData.spin.rotation.x = t * 6);
    if (o.g.userData.sb) o.g.userData.sb.rotation.x = t * 3;
    if (t >= o.t) passed++;
    if (Math.abs(t - o.t) < .12) shake = 1 - Math.abs(t - o.t) / .12;
    if (t > o.t - 1.05 && t < o.t - .12) cue = o;
  }
  cam.position.x += (rnd() - .5) * .06 * shake; cam.position.y += (rnd() - .5) * .06 * shake;
  R.render(scene, cam);
  // UI
  $('count').textContent = `${passed} / ${OBS.length}`;
  $('count').style.display = t < 2.1 ? 'none' : 'block';
  const ti = $('title'); ti.style.display = t < 2.1 ? 'block' : 'none'; if (t < 2.1) ti.style.transform = `scale(${1 + Math.max(0, .25 - t) * 1.2})`;
  let ph = null; for (const p of CFG.phases) if (t >= p[0] && t < p[0] + 1.4) ph = p;
  const pe = $('phase'); pe.style.display = ph ? 'block' : 'none'; if (ph) { pe.querySelector('.a').textContent = ph[1]; pe.querySelector('.b').textContent = ph[2]; pe.style.transform = `scale(${1 + Math.max(0, .15 - (t - ph[0])) * 2})`; }
  const ce = $('cue');
  const showCue = cue && (cue.mode === 'normal' || cue.mode === 'lie' || cue.mode === 'fast');
  ce.style.display = showCue ? 'block' : 'none';
  if (showCue) { const k = cue.mode === 'lie' ? OPP[cue.ty] : cue.ty; const a = ARW[k]; const rot = {L: 0, R: 180, D: -90, J: 90}[k]; ce.querySelector('.ar').innerHTML = `<svg width="150" height="110" viewBox="0 0 150 110" style="transform:rotate(${rot}deg)"><path d="M12 55 L62 10 L62 36 L140 36 L140 74 L62 74 L62 100 Z" fill="${a[2]}" stroke="#000" stroke-width="9" stroke-linejoin="round"/></svg>`; ce.querySelector('.tx').textContent = a[1]; const off = {L: -170, R: 170, D: 0, J: 0}[k]; const top = {D: 760, J: 330}[k] || 470; ce.style.top = top + 'px'; ce.style.transform = `translateX(${off}px)`; }
  $('end').style.display = t > DUR - 1.6 ? 'block' : 'none';
  $('flash').style.opacity = (shake * .12).toFixed(3);
  return true;
};
window.READY = true;
