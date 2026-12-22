// Toy models for the 110 Pest Control dollhouse. Everything is built from code, no downloads.
import * as T from 'three';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';

const cache = new Map();
export const M = (c, o = {}) => {
  const k = c + JSON.stringify(o);
  if (!cache.has(k)) cache.set(k, new T.MeshStandardMaterial({ color: c, roughness: .72, metalness: 0, ...o }));
  return cache.get(k);
};
export const mesh = (g, mat, p, r, s) => {
  const m = new T.Mesh(g, typeof mat === 'number' ? M(mat) : mat);
  if (p) m.position.set(...p); if (r) m.rotation.set(...r); if (s) Array.isArray(s) ? m.scale.set(...s) : m.scale.setScalar(s);
  m.castShadow = m.receiveShadow = true; return m;
};
export const group = (...k) => { const g = new T.Group(); k.flat(9).forEach(x => x && g.add(x)); return g; };
export const at = (o, x, y, z, ry = 0, s = 1) => { o.position.set(x, y, z); o.rotation.y = ry; o.scale.setScalar(s); return o; };
export const box = (w, h, d, c, p, r, rad = .06) => mesh(new RoundedBoxGeometry(w, h, d, 2, Math.min(rad, w / 2.01, h / 2.01, d / 2.01)), c, p, r);
export const ball = (r, c, p, s) => mesh(new T.SphereGeometry(r, 22, 16), c, p, null, s);
export const cyl = (a, b, h, c, p, r, n = 20) => mesh(new T.CylinderGeometry(a, b, h, n), c, p, r);
export const tube = (pts, r, c, n = 20) => mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(p => new T.Vector3(...p))), n, r, 7), c);

const INK = 0x211915, RED = 0xc4161c;
// ---------- pests: glossy, anatomically sane, nose points to +x, feet at y=0 ----------
const eyeMat = new T.MeshPhysicalMaterial({ color: 0x120c0a, roughness: .08, clearcoat: 1, emissive: 0xffd27a, emissiveIntensity: 0 });
export const eyeGlow = eyeMat;
const G = (c, o = {}) => { const k = 'G' + c + JSON.stringify(o); if (!cache.has(k)) cache.set(k, new T.MeshPhysicalMaterial({ color: c, roughness: .3, clearcoat: 1, clearcoatRoughness: .14, ...o })); return cache.get(k); };
const wingMat = new T.MeshPhysicalMaterial({ color: 0xf0f8fb, transparent: true, opacity: .42, side: 2, roughness: .12, clearcoat: 1, depthWrite: false });
// body turned on a lathe along x: pts are [x, radius]; h and w flatten it
const turned = (pts, mat, h = 1, w = 1, p = [0, 0, 0]) => { const c = new T.CatmullRomCurve3(pts.map(([x, r]) => new T.Vector3(Math.max(r, .001), x, 0))).getPoints(44).map(v => new T.Vector2(Math.max(0, v.x), v.y)); const m = mesh(new T.LatheGeometry(c, 34), mat, p, [0, 0, -Math.PI / 2]); m.material.side = 2; const g = group(m); g.scale.set(1, h, w); return g; };
const taper = (pts, r0, r1, mat, n = 22) => { const c = new T.CatmullRomCurve3(pts.map(p => new T.Vector3(...p)), false, 'catmullrom', .35), g = new T.TubeGeometry(c, n, 1, 7), P = g.attributes.position, q = new T.Vector3(), o = new T.Vector3(); for (let i = 0; i <= n; i++) { c.getPointAt(i / n, o); const r = r0 + (r1 - r0) * i / n; for (let j = 0; j <= 7; j++) { const k = i * 8 + j; q.fromBufferAttribute(P, k).sub(o).multiplyScalar(r).add(o); P.setXYZ(k, q.x, q.y, q.z); } } g.computeVertexNormals(); return mesh(g, mat); };
// six legs: front reach forward, middle out, rear sweep back
const six = (mat, { x = 0, y = .2, z = .15, gap = .2, len = .7, knee = .25, r = .03, sweep = [.55, -.08, -.75] }) => [1, 0, -1].flatMap((k, i) => [-1, 1].map(s => { const a = sweep[i], L = len * (i === 2 ? 1.2 : 1); return taper([[x + k * gap, y, s * z], [x + k * gap + a * L * .45, y + knee, s * (z + L * .42)], [x + k * gap + a * L * .85, .06, s * (z + L * .86)], [x + k * gap + a * L * 1.15, .01, s * (z + L)]], r, r * .4, mat); }));
const cap = (dir, ang, mat, lift = 1.012) => { const m = mesh(new T.SphereGeometry(lift, 24, 8, 0, 6.2832, 0, ang), mat); m.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), new T.Vector3(...dir).normalize()); m.castShadow = false; return m; };

export function roach() {
  const b = G(0x7a3413), w = G(0x8f4419, { roughness: .24 }), t = G(0xd79a55), d = G(0x3c180a);
  const wing = s => { const g = turned([[-1.05, 0], [-.95, .16], [-.5, .3], [.05, .31], [.34, .2], [.4, 0]], w, .34, .95); g.position.set(-.05, .3, s * .15); g.rotation.set(s * .14, s * -.055, 0); return g; };
  return group(turned([[-.95, 0], [-.8, .22], [-.2, .37], [.35, .3], [.5, 0]], b, .42, 1.05, [0, 0, 0]).translateY(.2), wing(-1), wing(1),
    turned([[.2, 0], [.26, .3], [.45, .37], [.66, .24], [.74, 0]], t, .42, 1.02).translateY(.29), turned([[.33, 0], [.37, .17], [.47, .22], [.58, .13], [.62, 0]], d, .5, 1.05).translateY(.35),
    ball(.14, d, [.74, .22, 0], [.9, .9, 1.15]), [-1, 1].map(s => ball(.055, eyeMat, [.78, .26, s * .12])),
    six(b, { x: .1, y: .17, z: .22, gap: .24, len: .72, knee: .1, r: .038 }), [-1, 1].map(s => taper([[.82, .28, s * .07], [1.2, .52, s * .3], [1.7, .42, s * .75], [2.05, .2, s * 1.2]], .016, .006, d, 34)));
}
export function ant() {
  const c = G(0x3b160c, { roughness: .22 }), d = G(0x240c06, { roughness: .2 });
  return group(turned([[-.92, 0], [-.8, .17], [-.52, .27], [-.24, .17], [-.17, 0]], d, .92, 1).translateY(.36), ball(.065, c, [-.12, .33, 0]), turned([[-.08, 0], [.02, .11], [.2, .15], [.36, .1], [.42, 0]], c, 1, .85).translateY(.36),
    turned([[.38, 0], [.44, .15], [.6, .2], [.78, .14], [.85, 0]], c, .85, 1.02).translateY(.38), [-1, 1].map(s => [ball(.04, eyeMat, [.62, .45, s * .16]), taper([[.8, .33, s * .06], [.92, .3, s * .09], [.95, .3, s * .02]], .025, .01, d, 8), taper([[.74, .44, s * .07], [.92, .66, s * .24], [1.18, .52, s * .34], [1.3, .42, s * .33]], .02, .016, c)]),
    six(c, { x: .15, y: .33, z: .07, gap: .1, len: .62, knee: .24, r: .027, sweep: [.75, -.05, -.9] }));
}
export function bedbug() {
  const c = G(0x8e2a1a), d = G(0x5c170d), body = new T.Group(); body.position.set(-.12, .2, 0); body.scale.set(.66, .2, .54);
  body.add(mesh(new T.SphereGeometry(1, 40, 24), c)); for (let i = 0; i < 6; i++) { const x = -.78 + i * .27, r = Math.sqrt(1 - x * x) * 1.006; body.add(mesh(new T.TorusGeometry(r, .022, 6, 44), d, [x, 0, 0], [0, Math.PI / 2, 0])); }
  return group(body, turned([[.36, 0], [.4, .2], [.52, .25], [.62, .14], [.66, 0]], d, .55, 1.25).translateY(.21), ball(.1, d, [.7, .2, 0], [1.1, .8, 1]), [-1, 1].map(s => [ball(.04, eyeMat, [.72, .22, s * .1]), taper([[.77, .22, s * .05], [.95, .3, s * .16], [1.1, .22, s * .24]], .018, .01, d, 10)]),
    six(c, { x: .2, y: .16, z: .24, gap: .16, len: .46, knee: .08, r: .03 }));
}
export function termite() {
  const c = G(0xf1dcae, { roughness: .38 }), h = G(0xc27a2c), j = G(0x5a2a0c);
  return group([0, 1, 2, 3, 4, 5].map(i => ball([.2, .235, .24, .22, .18, .12][i], c, [-.08 - i * .125, .24, 0], [.62, .85, 1])), ball(.15, c, [.08, .24, 0], [1, .85, 1]), turned([[.12, 0], [.18, .17], [.36, .21], [.55, .15], [.6, 0]], h, .85, 1).translateY(.26),
    [-1, 1].map(s => [taper([[.55, .24, s * .08], [.7, .23, s * .1], [.76, .23, s * .02]], .03, .008, j, 8), taper([[.5, .32, s * .1], [.68, .4, s * .24], [.86, .32, s * .32]], .017, .013, c, 10)]), six(c, { x: .06, y: .2, z: .1, gap: .1, len: .36, knee: .08, r: .024 }));
}
export function spider() {
  const c = G(0x17121a, { roughness: .16 }), l = [];
  for (const s of [-1, 1]) for (let i = 0; i < 4; i++) { const a = [1.05, .42, -.32, -1.0][i], L = [1.15, .9, .9, 1.2][i], x = Math.sin(a), z = s * Math.cos(a); l.push(taper([[.12 + x * .16, .36, z * .16], [.12 + x * L * .5, .86, z * L * .5], [.12 + x * L * .85, .4, z * L * .85], [.12 + x * L * 1.08, .01, z * L * 1.08]], .042, .014, c, 26)); }
  const ab = new T.Group(); ab.position.set(-.42, .5, 0); ab.scale.set(.46, .42, .42); const red = G(0xd11a1f); ab.add(mesh(new T.SphereGeometry(1, 36, 24), c), cap([-.35, 1, 0], .2, red), cap([.18, 1, 0], .2, red), cap([-.08, 1, 0], .1, red));
  return group(ab, ball(.2, c, [.12, .38, 0], [1.2, .8, 1]), [-1, 1].map(s => [ball(.035, eyeMat, [.34, .43, s * .06]), taper([[.3, .34, s * .08], [.46, .34, s * .12], [.52, .2, s * .1]], .03, .015, c, 8)]), l);
}
export function mosquito() {
  const c = G(0x2f2b33), b = G(0x8c8478), g = new T.Group();
  const wings = [-1, 1].map(s => { const sh = new T.Shape(); sh.moveTo(0, 0); sh.bezierCurveTo(-.3, .16, -.95, .24, -1.2, .06); sh.bezierCurveTo(-1.25, -.08, -.6, -.14, 0, 0); const m = mesh(new T.ShapeGeometry(sh, 20), wingMat, [0, 0, 0], [-Math.PI / 2, 0, 0]); m.castShadow = false; const y = group(m); y.rotation.y = s * .52; const p = group(y); p.position.set(.06, .84, s * .06); g.add(p); return p; });
  const leg = (x, a, L, up) => [-1, 1].map(s => taper([[x, .62, s * .07], [x + a * .4, .62 + up, s * L * .45], [x + a * .85, .3, s * L * .8], [x + a * 1.2, .01, s * L]], .02, .007, c, 26));
  g.add(group(turned([[-.14, 0], [-.08, .13], [.08, .18], [.22, .11], [.27, 0]], c, 1.1, .95).translateY(.72), taper([[-.08, .7, 0], [-.45, .68, 0], [-.95, .5, 0]], .085, .03, c), [0, 1, 2, 3, 4].map(i => mesh(new T.TorusGeometry(.078 - i * .009, .012, 6, 20), b, [-.22 - i * .14, .695 - i * .026 - (i > 2 ? (i - 2) * .02 : 0), 0], [0, Math.PI / 2, 0])),
    ball(.1, c, [.34, .7, 0]), [-1, 1].map(s => [ball(.062, eyeMat, [.38, .72, s * .06]), taper([[.4, .74, s * .03], [.55, .86, s * .1], [.68, .84, s * .16]], .012, .005, c, 8)]), taper([[.42, .67, 0], [.62, .55, 0], [.86, .36, 0]], .02, .008, c, 10), leg(.14, .7, .62, .22), leg(.06, .02, .78, .24), leg(-.02, -.75, .7, .34)));
  g.userData.wings = wings; return g;
}
export function rat() {
  const c = M(0x6f625a, { roughness: .85 }), belly = M(0x9a8c82, { roughness: .9 }), p = M(0xd59a90, { roughness: .55 }), g = new T.Group();
  g.add(turned([[-1.05, 0], [-.98, .34], [-.55, .62], [0, .58], [.5, .42], [.86, .36], [1.2, .22], [1.44, .09], [1.5, 0]], c, .95, .82).translateY(.56), turned([[-.85, 0], [-.6, .4], [0, .42], [.6, .28], [.8, 0]], belly, .7, .8).translateY(.36), ball(.06, p, [1.5, .56, 0]),
    ...[-1, 1].flatMap(s => [ball(.075, eyeMat, [1.08, .74, s * .2]), mesh(new T.SphereGeometry(.2, 22, 14), c, [.74, .96, s * .26], [0, s * -.5, s * .25], [.32, 1, .9]), mesh(new T.SphereGeometry(.15, 22, 14), p, [.79, .96, s * .275], [0, s * -.5, s * .25], [.3, 1, .9]),
      ball(.13, p, [.62, .05, s * .24], [1.5, .45, .8]), ball(.15, p, [-.55, .05, s * .4], [1.7, .45, .8]), ball(.34, c, [-.55, .34, s * .32], [1.15, .9, .6]), ...[0, 1, 2].map(i => taper([[1.38, .55, s * .06], [1.5, .55 + (i - 1) * .1, s * .3], [1.48, .5 + (i - 1) * .2, s * .52]], .007, .003, belly, 8))]),
    taper([[-1, .4, 0], [-1.5, .12, .25], [-2.05, .08, .1], [-2.5, .06, -.4], [-2.8, .1, -.35]], .075, .02, p, 40)); return g;
}
export function ladybug() {
  const g = new T.Group(), k = G(0x120e0d, { roughness: .2 }), red = G(0xcf1319, { roughness: .16, side: 2 }), white = G(0xfff8ec);
  const half = s => { const q = new T.Group(), d = new T.Group(); q.position.set(.5, .3, 0); d.position.set(-.6, 0, 0); d.scale.set(.86, .7, .76);
    d.add(mesh(new T.SphereGeometry(1, 40, 26, s > 0 ? Math.PI : 0, Math.PI, 0, Math.PI / 2), red)); [[.45, .74, .5, .17], [-.12, .72, .72, .2], [-.62, .62, .38, .17]].forEach(([x, y, z, a]) => d.add(cap([x, y, s * z], a, k))); q.add(d); return q; };
  const R = half(1), L = half(-1), wings = [-1, 1].map(s => { const sh = new T.Shape(); sh.moveTo(0, 0); sh.bezierCurveTo(-.4, .42, -1.5, .5, -1.6, .12); sh.bezierCurveTo(-1.55, -.2, -.6, -.2, 0, 0); const m = mesh(new T.ShapeGeometry(sh, 20), wingMat, null, [-Math.PI / 2, 0, 0]); m.castShadow = false; const y = group(m); y.rotation.y = s * .8; const p = group(y); p.position.set(.3, .72, s * .1); return p; });
  g.add(R, L, ...wings, ball(1, k, [-.1, .3, 0], [.84, .24, .74]), turned([[.42, 0], [.46, .42], [.66, .46], [.86, .3], [.92, 0]], k, .82, 1.05).translateY(.42), ...[-1, 1].flatMap(s => [ball(.13, white, [.74, .58, s * .3], [.75, .75, .6]), ball(.05, eyeMat, [1.02, .46, s * .15]), taper([[1, .5, s * .1], [1.16, .62, s * .22], [1.28, .6, s * .3]], .022, .03, k, 8)]), ball(.2, k, [.92, .4, 0], [.85, .85, 1.1]),
    ...six(k, { x: .15, y: .2, z: .45, gap: .32, len: .5, knee: .08, r: .05 }));
  g.userData = { R, L, wings }; return g;
}

// ---------- plants and people ----------
function frond(len, w) {
  const n = 14, v = [], ix = [];
  for (let i = 0; i <= n; i++) {
    const t = i / n, x = len * Math.sin(t * 1.35) / Math.sin(1.35), y = .55 * Math.sin(t * 2.2) - t * t * len * .42, ww = w * Math.sin(Math.PI * Math.min(1, t * .93 + .07)) * (i % 2 ? 1 : .62);
    v.push(x, y - ww * .45, -ww, x, y, 0, x, y - ww * .45, ww);
    if (i < n) { const a = i * 3; for (const [p, q] of [[0, 1], [1, 2]]) ix.push(a + p, a + q, a + p + 3, a + q, a + q + 3, a + p + 3); }
  }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(v, 3)); g.setIndex(ix); g.computeVertexNormals(); return g;
}
export function palm(h = 7, lean = .8) {
  const g = new T.Group(), top = new T.Group(), n = 15;
  for (let i = 0; i < n; i++) { const t = i / n; g.add(cyl(.2 - t * .05, .27 - t * .06, h / n * 1.06, i % 2 ? 0xb98d5e : 0xa97d50, [lean * t * t, h * (t + .5 / n), 0], [0, 0, -2 * lean * t / h], 12)); }
  const geo = frond(2.7, .42), a = new T.MeshStandardMaterial({ color: 0x4f9a52, side: 2, roughness: .8 }), b = new T.MeshStandardMaterial({ color: 0x6db565, side: 2, roughness: .8 });
  for (let i = 0; i < 11; i++) { const f = mesh(geo, i % 2 ? a : b); f.rotation.set(0, i / 11 * 6.283, .25 + (i % 3) * .2, 'YXZ'); f.scale.setScalar(.85 + (i % 3) * .1); top.add(f); }
  for (let i = 0; i < 4; i++) top.add(ball(.19, 0x7a4c28, [Math.cos(i * 1.6) * .24, -.12, Math.sin(i * 1.6) * .24]));
  top.position.set(lean, h, 0); g.add(top); g.userData.top = top; return g;
}
export function bush(s = 1, flowers = true) {
  const g = new T.Group();
  [[0, .5, 0, .72], [-.7, .38, .1, .55], [.72, .4, -.05, .58], [.2, .32, .45, .5], [-.3, .3, .42, .45]].forEach(([x, y, z, r], i) => g.add(mesh(new T.IcosahedronGeometry(r, 2), i % 2 ? 0x5a9c58 : 0x6bb067, [x, y, z])));
  if (flowers) for (let i = 0; i < 17; i++) { const a = i * 2.4, q = .35 + (i % 5) * .2; g.add(ball(.085, i % 3 ? 0xe8559a : 0xffa3c8, [Math.cos(a) * q, .55 + ((i * 7) % 5) * .1 - q * .2, .42 + Math.abs(Math.sin(a)) * .42])); }
  g.scale.setScalar(s); return g;
}
export function tech(lady) {
  const skin = 0xdfa77f, pink = 0xf6c3cf, gray = 0x878d95, glove = 0x2fb58d, hair = lady ? 0x241a18 : 0x7f7f80, g = new T.Group();
  const arm = (from, to) => { const a = new T.Vector3(...from), b = new T.Vector3(...to); return group(tube([from, a.clone().lerp(b, .5).add(new T.Vector3(0, -.05, 0)).toArray(), to], .1, pink, 8), ball(.13, glove, to)); };
  g.add(...[-1, 1].map(s => group(cyl(.15, .13, .8, gray, [0, .5, s * .17]), box(.42, .16, .24, INK, [.07, .08, s * .17], null, .08))),
    mesh(new T.CapsuleGeometry(.33, .5, 6, 18), pink, [0, 1.25, 0], null, [.85, 1, 1.05]), box(.5, .07, .62, INK, [0, .93, 0], null, .03), cyl(.11, .12, .14, skin, [0, 1.85, 0]),
    ball(.33, skin, [.02, 2.15, 0]), mesh(new T.SphereGeometry(.355, 22, 14, 0, 6.29, 0, 1.45), hair, [-.03, 2.17, 0], [0, 0, .32]), ...[-1, 1].map(s => ball(.042, INK, [.32, 2.17, s * .12])), ball(.05, 0xc98a66, [.36, 2.08, 0]),
    box(.1, .1, .02, RED, [.27, 1.45, .16], [0, .4, 0], .02), arm([.05, 1.55, .36], [.72, 1.25, .3]), arm([-.05, 1.55, -.36], [-.05, .95, -.5]),
    cyl(.17, .17, .5, M(0xd3d8dc, { metalness: .75, roughness: .25 }), [-.02, .62, -.55]), cyl(.06, .1, .12, 0xc99a3a, [-.02, .92, -.55]),
    tube([[0, .85, -.5], [.3, .35, -.4], [.6, .55, .1], [.72, 1.2, .3]], .032, RED), tube([[.72, 1.25, .3], [1.2, 1.1, .3], [1.6, .85, .3]], .026, 0x9aa1a7));
  if (lady) g.add(ball(.17, hair, [-.33, 2.32, 0]), mesh(new T.TorusGeometry(.335, .06, 8, 26), 0x17131a, [0, 2.26, 0], [Math.PI / 2, -.25, 0]));
  const mist = new T.Group(); for (let i = 0; i < 12; i++) { const m = ball(.07, new T.MeshStandardMaterial({ color: 0xd8f3ff, transparent: true, opacity: .8 }), [1.65, .82, .3]); m.castShadow = false; mist.add(m); }
  g.add(mist); g.userData.mist = mist; return g;
}

export function building() {
  const g = new T.Group(), c = 0xf7e6c6, glass = M(0x8fcbdd, { roughness: .15 });
  g.add(box(5, 8, 3, c, [-.6, 4, 0], null, .08), box(5.4, .4, 3.4, 0xd36f42, [-.6, 8.1, 0]), box(2.6, 5, 2.8, 0xf2c3a4, [3, 2.5, .1], null, .08), box(2.9, .35, 3.1, 0xd36f42, [3, 5.1, .1]));
  for (let r = 0; r < 5; r++) for (let k = 0; k < 4; k++) if (r || k < 1 || k > 2) { const x = -2.4 + k * 1.2, y = 1.1 + r * 1.45; g.add(box(.72, .85, .08, glass, [x, y, 1.5], null, .03), box(.95, .1, .35, 0x2a8f89, [x, y - .5, 1.62]), box(.05, .85, .1, 0xfffaf0, [x, y, 1.52], null, .02)); }
  for (let r = 0; r < 3; r++) for (let k = 0; k < 2; k++) g.add(box(.66, .8, .08, glass, [2.5 + k * 1.05, 1.1 + r * 1.45, 1.5], null, .03));
  g.add(box(1.5, 1.7, .12, 0x2a8f89, [-.6, .85, 1.52]), box(.05, 1.7, .14, 0x1f6f6a, [-.6, .85, 1.54], null, .02), box(2, .16, .9, 0xc4161c, [-.6, 1.85, 1.85]));
  g.add(mesh(new T.CylinderGeometry(5.4, 5.3, .4, 60), 0x79b35c, [.4, -.2, 0], null, [1, 1, .62]), at(palm(4.6, -.5), -4, 0, 1.2, 0, .8), at(palm(3.8, .4), 4.9, 0, 1, 0, .8), at(bush(.62), 1.1, 0, 2.2), at(bush(.55), -2.3, 0, 2.3));
  return g;
}
export function report() {
  const g = new T.Group();
  g.add(box(7, 1.2, 1.6, 0xc78d52, [0, .6, 0], null, .06), tube([[-.2, 1.22, .3], [.5, 1.24, .1], [1, 1.22, .45], [1.7, 1.24, .15], [2.4, 1.22, .4]], .17, 0x4a270f, 40), at(termite(), .6, 1.2, .3, .4, .95), at(termite(), 1.9, 1.2, .35, 2.7, .85));
  const b = group(box(2.7, 3.7, .16, 0x8a5a3a, [0, 0, 0], null, .12), box(2.35, 3.25, .06, 0xffffff, [0, -.12, .11], null, .03), box(1.1, .35, .22, M(0xb7c1c6, { metalness: .6, roughness: .3 }), [0, 1.72, .12], null, .1));
  for (let i = 0; i < 5; i++) { const y = 1 - i * .55; b.add(box(.28, .28, .03, 0xe8edef, [-.8, y, .15], null, .04), box([1.35, 1, 1.45, .85, 1.2][i], .1, .03, 0xb9c2c6, [-.4 + [1.35, 1, 1.45, .85, 1.2][i] / 2, y, .15], null, .03)); if (i !== 3) b.add(tube([[-.92, y, .19], [-.83, y - .09, .19], [-.64, y + .16, .19]], .04, 0xc4161c, 8)); }
  b.position.set(-1.9, 2.95, .1); b.rotation.set(-.14, .2, .05); g.add(b);
  const lens = mesh(new T.CylinderGeometry(1.02, 1.02, .08, 40), new T.MeshStandardMaterial({ color: 0xdff4fb, transparent: true, opacity: .3, roughness: .05 }), [0, 0, 0], [Math.PI / 2, 0, 0]); lens.castShadow = false;
  const z = group(mesh(new T.TorusGeometry(1.06, .13, 14, 44), M(0x211915, { roughness: .35 })), lens, cyl(.16, .2, 1.7, 0xc4161c, [1.35, -1.35, 0], [0, 0, .785]));
  z.position.set(1.25, 2.35, 1.25); z.rotation.set(-.35, -.1, 0); g.add(z); return g;
}
export function shieldhouse() {
  const g = new T.Group(), s = new T.Shape(); s.moveTo(0, 1.5); s.quadraticCurveTo(.7, 1.15, 1.25, 1.15); s.quadraticCurveTo(1.3, -.7, 0, -1.5); s.quadraticCurveTo(-1.3, -.7, -1.25, 1.15); s.quadraticCurveTo(-.7, 1.15, 0, 1.5);
  const pr = new T.Shape(); pr.moveTo(-2.5, 0); pr.lineTo(2.5, 0); pr.lineTo(0, 1.9); pr.closePath();
  g.add(box(4, 2.7, 2.6, 0xf7e6c6, [0, 1.35, 0], null, .08), mesh(new T.ExtrudeGeometry(pr, { depth: 3, bevelEnabled: true, bevelSize: .06, bevelThickness: .06 }), 0xd36f42, [0, 2.65, -1.5]),
    box(.8, .9, .1, M(0x8fcbdd, { roughness: .15 }), [-1.3, 1.6, 1.3]), box(.8, .9, .1, M(0x8fcbdd, { roughness: .15 }), [1.3, 1.6, 1.3]),
    mesh(new T.ExtrudeGeometry(s, { depth: .22, bevelEnabled: true, bevelSize: .08, bevelThickness: .08 }), M(0xc4161c, { roughness: .35 }), [0, 1.65, 1.75]), tube([[-.55, 1.65, 2.1], [-.12, 1.2, 2.1], [.62, 2.2, 2.1]], .13, 0xffffff, 12));
  return g;
}
