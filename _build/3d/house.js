// The dollhouse: a two-storey South Florida home whose front swings open.
import * as T from 'three';
import { M, mesh, group, at, box, ball, cyl, tube, roach, ant, bedbug, termite, spider, mosquito, rat, palm, bush, tech } from './models.js';

const CREAM = 0xf7e6c6, TEAL = 0x2a8f89, TERRA = 0xd36f42, INK = 0x211915, WOOD = 0xb98253, RED = 0xc4161c, WHITE = 0xfffaf0;
const W = 5, D = 2.3, F2 = 3.2, EAVE = 6.3, APEX = 9.3;

function arch(cx, y0, y1, r) { const p = new T.Path(); p.moveTo(cx - r, y0); p.lineTo(cx + r, y0); p.lineTo(cx + r, y1); p.absarc(cx, y1, r, 0, Math.PI); p.lineTo(cx - r, y0); return p; }
function facadeHalf() { // right half, hinged at x=W; left is a mirror
  const s = new T.Shape(); s.moveTo(W, 0); s.lineTo(W, EAVE); s.lineTo(0, APEX); s.lineTo(0, 2.55); s.absarc(0, 1.7, .85, Math.PI / 2, 0, true); s.lineTo(.85, 0); s.closePath();
  s.holes.push(arch(2.9, .85, 1.65, .72), arch(2.9, 4, 4.75, .62));
  const g = new T.Group(), wall = mesh(new T.ExtrudeGeometry(s, { depth: .2, bevelEnabled: false, curveSegments: 20 }), CREAM, [0, 0, 0]); g.add(wall);
  const glass = new T.MeshStandardMaterial({ color: 0x9fd4e4, roughness: .12, metalness: .1, transparent: true, opacity: .55 }); g.userData.glass = glass;
  for (const [y0, y1, r] of [[.85, 1.65, .72], [4, 4.75, .62]]) {
    const gs = new T.Shape(); const p = arch(2.9, y0, y1, r); gs.curves = p.curves;
    const gl = mesh(new T.ShapeGeometry(gs, 18), glass, [0, 0, .1]); gl.castShadow = false; g.add(gl);
    g.add(box(.06, y1 - y0 + r, .07, WHITE, [2.9, (y0 + y1 + r) / 2, .12]), box(r * 2, .06, .07, WHITE, [2.9, y1, .12]), box(r * 2 + .3, .12, .3, TERRA, [2.9, y0 - .06, .2]));
    for (const k of [-1, 1]) { const x = 2.9 + k * (r + .24), h = y1 - y0 + .35; g.add(box(.36, h, .09, TEAL, [x, y0 + h / 2, .25])); for (let i = 1; i < 6; i++) g.add(box(.28, .035, .04, 0x1f6f6a, [x, y0 + h * i / 6, .3], null, .01)); }
  }
  const ds = new T.Shape(); ds.moveTo(.02, 0); ds.lineTo(.8, 0); ds.lineTo(.8, 1.7); ds.absarc(0, 1.7, .8, 0, Math.PI / 2); ds.lineTo(.02, 0);
  g.add(mesh(new T.ExtrudeGeometry(ds, { depth: .1, bevelEnabled: false, curveSegments: 16 }), TEAL, [0, 0, .06]), ball(.06, 0xf0c04a, [.14, 1.1, .2]), box(.5, .6, .03, 0x1f6f6a, [.42, .55, .165], null, .02), box(.5, .55, .03, 0x1f6f6a, [.4, 1.35, .165], null, .02));
  g.add(mesh(new T.TorusGeometry(.93, .08, 8, 24, Math.PI / 2), WHITE, [0, 1.7, .22]), box(.16, 1.7, .16, WHITE, [.93, .85, .22]));
  g.add(mesh(new T.TorusGeometry(.42, .07, 8, 24, Math.PI), WHITE, [0, 7.2, .22], [0, 0, -Math.PI / 2]), mesh(new T.CircleGeometry(.4, 20, -Math.PI / 2, Math.PI), glass, [0, 7.2, .215]));
  g.add(box(W, .1, .12, WHITE, [W / 2, F2 + .05, .22]));
  return g;
}
function vine() { const g = new T.Group(); for (let i = 0; i < 46; i++) { const t = i / 46, x = 4.72 - Math.sin(t * 7) * .22 - (t > .75 ? (t - .75) * 7 : 0), y = .2 + t * 5.6; g.add(mesh(new T.IcosahedronGeometry(.15 + (i % 3) * .04, 1), i % 4 ? (i % 2 ? 0xe8559a : 0xf47fb2) : 0x5a9c58, [x + ((i * 13) % 7 - 3) * .05, y, .3 + (i % 4) * .04])); } return g; }

function roof() {
  const g = new T.Group(), len = 6.75, ang = Math.atan2(APEX - EAVE, W);
  const tile = new T.CylinderGeometry(.17, .19, 1.22, 10, 1, false), im = new T.InstancedMesh(tile, M(0xffffff, { roughness: .8 }), 19 * 6 * 2), d = new T.Object3D(), c = new T.Color(); let n = 0;
  for (const s of [-1, 1]) {
    g.add(box(len, .16, D * 2 + 1, 0xb85c35, [s * (W + .75) / 2, (APEX + EAVE) / 2 - .12, 0], [0, 0, -s * ang], .05));
    for (let r = 0; r < 6; r++) for (let k = 0; k < 19; k++) {
      const t = (r + .5) / 6 * len; d.position.set(s * (t * Math.cos(ang)), APEX + .1 - t * Math.sin(ang), -D - .42 + k * (D * 2 + .84) / 18); d.rotation.set(0, 0, s * (Math.PI / 2 - ang) + (s > 0 ? 0 : 0)); d.updateMatrix(); im.setMatrixAt(n, d.matrix);
      im.setColorAt(n++, c.set([TERRA, 0xc9633a, 0xdd7f50, 0xcb6c43][(r * 5 + k * 3) % 4]));
    }
  }
  im.castShadow = im.receiveShadow = true; g.add(im); g.add(cyl(.22, .22, D * 2 + 1, 0xc05f38, [0, APEX + .16, 0], [Math.PI / 2, 0, 0])); return g;
}

function rooms(bugs) {
  const g = new T.Group(); const add0 = g.add.bind(g); g.add = (...k) => { k.flat(9).forEach(o => o && add0(o)); return g; };
  const wallp = (c, x, y, w, h) => box(w, h, .06, c, [x, y, -D + .16], null, .01);
  g.add(box(W * 2, .22, D * 2, 0xc9995f, [0, .0, 0]), box(W * 2, .24, D * 2, WOOD, [0, F2, 0]), box(W * 2, .22, D * 2, WOOD, [0, EAVE, 0]),
    box(W * 2, EAVE, .2, CREAM, [0, EAVE / 2, -D]), box(.2, EAVE, D * 2, CREAM, [-W, EAVE / 2, 0]), box(.2, EAVE, D * 2, CREAM, [W, EAVE / 2, 0]),
    wallp(0xe9a986, -2.6, 1.6, 4.7, 3), wallp(0xf3cf74, 2.6, 1.6, 4.7, 3), wallp(0x8fbccb, -2.5, 4.75, 4.9, 2.9), wallp(0xbfdccb, 2.5, 4.75, 4.9, 2.9), box(.16, 2.9, D * 2, CREAM, [0, 4.75, 0]));
  const back = new T.Shape(); back.moveTo(-W, 0); back.lineTo(W, 0); back.lineTo(0, APEX - EAVE); g.add(mesh(new T.ShapeGeometry(back), 0xcf9f68, [0, EAVE, -D + .1]));
  for (let i = -3; i <= 3; i++) if (i) g.add(box(.12, (APEX - EAVE) * (1 - Math.abs(i) / 4.2), .1, 0x9a6b3f, [i * 1.2, EAVE + (APEX - EAVE) * (1 - Math.abs(i) / 4.2) / 2, -D + .2]));
  // the wall termites are eating: its cut edge faces you
  g.add(box(.62, 3, D * 2 - .2, 0xc78d52, [0, 1.6, 0], null, .02), box(.1, 3, .1, CREAM, [-.36, 1.6, D - .12]), box(.1, 3, .1, CREAM, [.36, 1.6, D - .12]));
  g.add(tube([[-.12, 2.9, D - .1], [.16, 2.5, D - .1], [-.14, 2.05, D - .1], [.15, 1.6, D - .1], [-.12, 1.1, D - .1], [.1, .7, D - .1]], .13, 0x4a270f, 50));
  // attic
  g.add(box(1.1, .95, 1, 0xc99a62, [-1.7, EAVE + .6, -.5]), box(1.12, .06, .14, 0xe8cf9f, [-1.7, EAVE + 1.08, -.5]), box(.8, .6, .8, 0xd9b07a, [-.7, EAVE + .42, -.7]), box(1.2, .7, .8, 0x76452f, [2.1, EAVE + .46, -.8], null, .16), box(1.22, .07, .1, 0xf0c04a, [2.1, EAVE + .55, -.39]),
    ball(.3, 0xf3a9b6, [-2.7, EAVE + .2, .4], [1.6, .6, 1]), ball(.3, 0xf3a9b6, [-2.2, EAVE + .2, .7], [1.4, .55, 1]));
  // bedroom
  g.add(box(.18, 1.7, 1.9, 0x8a5a3a, [-3.7, F2 + .95, -.6]), box(2.7, .5, 1.8, WHITE, [-2.3, F2 + .52, -.6], null, .16), box(1.75, .56, 1.88, RED, [-1.75, F2 + .56, -.6], null, .18), box(.7, .26, 1.2, 0xffffff, [-3.2, F2 + .86, -.6], null, .12), box(.12, .8, 1.9, 0x8a5a3a, [-.86, F2 + .5, -.6]),
    box(1.5, 1.2, .08, WHITE, [-2.6, F2 + 2, -D + .24]), box(1.3, 1, .05, M(0x17324a, { emissive: 0x10283c }), [-2.6, F2 + 2, -D + .29]), ball(.15, M(0xfff0b8, { emissive: 0xfff0b8, emissiveIntensity: .8 }), [-2.25, F2 + 2.2, -D + .32], [1, 1, .3]),
    [-1, 1].map(s => box(.34, 1.5, .12, 0xd8627f, [-2.6 + s * .92, F2 + 1.95, -D + .34], null, .05)), box(1.6, .05, 1.1, 0xf4d9a0, [-1.9, F2 + .15, 1.2]), box(.6, .5, .5, 0xa9713f, [-4.3, F2 + .4, -.9]), ball(.2, M(0xffe6a8, { emissive: 0xffdf9a, emissiveIntensity: .25 }), [-4.3, F2 + .92, -.9]));
  // bathroom
  const tub = group(box(2.2, .75, 1.1, WHITE, [0, .62, 0], null, .3), box(1.9, .1, .8, 0xbfe6f2, [0, .97, 0], null, .05), [[-.4, .2], [.1, -.1], [.5, .15], [-.05, .2], [.3, -.2]].map(([x, z], i) => ball(.14 + i % 2 * .05, 0xffffff, [x, 1.06, z])), tube([[-.95, .95, -.3], [-.95, 1.5, -.3], [-.65, 1.6, -.2]], .05, 0xb7c1c6)); g.add(at(tub, 1.6, F2 + .1, -.7));
  g.add(box(1, .16, .7, 0xffffff, [3.7, F2 + 1.1, -1.6], null, .07), cyl(.1, .16, 1, 0xffffff, [3.7, F2 + .6, -1.6]), mesh(new T.CylinderGeometry(.5, .5, .06, 30), M(0xe9f8fd, { roughness: .1, metalness: .3 }), [3.3, F2 + 2.05, -D + .25], [Math.PI / 2, 0, 0]), box(1.3, .05, .8, 0xe8559a, [1.7, F2 + .15, .6], null, .02), box(.5, .75, .4, 0x7fb8a4, [2.95, F2 + .48, -1.7]));
  const web = new T.Group(), wm = new T.LineBasicMaterial({ color: 0xffffff, transparent: true, opacity: .85 }), pts = []; const c0 = new T.Vector3(4.88, F2 + 2.95, -.2);
  const ray = i => new T.Vector3(-Math.cos(i * .39), -Math.sin(i * .39), .12); for (let i = 0; i < 5; i++) { pts.push(c0, c0.clone().add(ray(i).multiplyScalar(1.35))); for (let r = 1; r < 5 && i < 4; r++) pts.push(c0.clone().add(ray(i).multiplyScalar(r * .29)), c0.clone().add(ray(i + 1).multiplyScalar(r * .29))); }
  web.add(new T.LineSegments(new T.BufferGeometry().setFromPoints(pts), wm)); g.add(web);
  // living room
  const sofa = group(box(2.6, .55, 1.1, TEAL, [0, .45, 0], null, .16), box(2.6, 1, .4, TEAL, [0, .85, -.45], null, .18), [-1, 1].map(s => box(.42, .85, 1.15, 0x237f79, [s * 1.3, .5, 0], null, .18)), box(.62, .5, .2, 0xf3cf74, [-.75, .92, -.1], [-.25, .2, 0], .1), box(.62, .5, .2, 0xe8559a, [.7, .92, -.1], [-.25, -.2, 0], .1)); g.add(at(sofa, -2.9, .1, -1.2));
  g.add(cyl(.05, .05, 1.9, INK, [-.95, 1.05, -1.3]), cyl(.28, .45, .5, M(0xffe1a0, { emissive: 0xffd98a, emissiveIntensity: .3 }), [-.95, 2.1, -1.3]), cyl(.32, .34, .07, INK, [-.95, .15, -1.3]), box(3.2, .05, 1.6, 0xb5452c, [-2.9, .14, .6], null, .02), box(2.8, .05, 1.25, 0xe8b27c, [-2.9, .15, .6], null, .02),
    box(1.1, .9, .08, 0x6e4526, [-3.6, 2.35, -D + .24]), box(.94, .74, .04, WHITE, [-3.6, 2.35, -D + .29]), ball(.24, RED, [-3.6, 2.32, -D + .33], [1.1, 1, .25]), ball(.12, INK, [-3.6, 2.58, -D + .33], [1.1, 1, .3]), box(.02, .46, .02, INK, [-3.6, 2.32, -D + .4]), [[-.11, .08], [.11, .08], [-.11, -.1], [.11, -.1]].map(([x, y]) => ball(.045, INK, [-3.6 + x, 2.32 + y, -D + .39], [1, 1, .3])));
  // kitchen
  g.add(box(1, 2.35, .95, 0xf1f5f4, [4.3, 1.3, -1.55], null, .12), box(.92, .03, .03, 0xaab4b8, [4.3, 1.75, -1.06]), box(.06, .4, .06, 0x8b979c, [3.95, 2.05, -1.04]), box(.06, .5, .06, 0x8b979c, [3.95, 1.4, -1.04]),
    box(3.2, .12, 1.15, 0x7f9095, [2.15, 1.22, -1.45], null, .04), box(1, 1.05, 1, 0x33373b, [1.1, .65, -1.5]), box(.7, .45, .05, M(0xe08b36, { emissive: 0xe0701c, emissiveIntensity: .35 }), [1.1, .55, -.98]), [0, 1, 2].map(i => ball(.05, 0xffffff, [.85 + i * .25, 1, -.98])), cyl(.22, .19, .28, RED, [1.1, 1.42, -1.5]), cyl(.24, .24, .03, INK, [1.1, 1.57, -1.5]),
    box(.08, 1.05, 1, WHITE, [1.66, .65, -1.5]), box(.08, 1.05, 1, WHITE, [3.7, .65, -1.5]), box(2, 1.05, .06, 0x2f2118, [2.68, .65, -1.95]), box(.9, .95, .06, WHITE, [1.35, .65, -.62], [0, -1.15, 0]), box(.9, .95, .06, WHITE, [3.95, .65, -.62], [0, 1.15, 0]),
    tube([[2.7, 1.2, -1.6], [2.7, .85, -1.6], [2.95, .7, -1.6], [2.95, .15, -1.6]], .07, 0xb7c1c6), cyl(.14, .14, .5, 0xf0c04a, [1.95, .4, -1.6]), cyl(.12, .14, .45, 0x4aa06a, [3.4, .37, -1.5]), box(.8, .05, .6, 0xd9e2e4, [2.7, 1.29, -1.4]), tube([[2.7, 1.28, -1.75], [2.7, 1.8, -1.75], [2.7, 1.85, -1.45], [2.7, 1.7, -1.4]], .05, 0xb7c1c6),
    box(1.5, .75, .5, WHITE, [1.6, 2.55, -1.9]), box(1.3, .75, .5, WHITE, [3.1, 2.55, -1.9]), box(.02, .7, .02, 0xc9bda3, [1.6, 2.55, -1.64]), box(.02, .7, .02, 0xc9bda3, [3.1, 2.55, -1.64]));

  // where everyone hides
  const put = (id, o, x, y, z, ry, s) => { at(o, x, y, z, ry, s); g.add(o); (bugs[id] ||= []).push(o); return o; };
  put('rat', rat(), .75, EAVE + .1, .75, -.35, .62);
  put('bed', bedbug(), -1.75, F2 + .84, .05, -.5, .62); put('bed', bedbug(), -1.15, F2 + .84, -.3, 2.4, .5); put('bed', bedbug(), -2.75, F2 + .77, .05, -1.2, .42);
  const sp = put('spider', spider(), 4.05, F2 + 1.6, .35, -1.3, .62); sp.add(tube([[-.34, .9, 0], [-.34, 2.1, 0]], .012, 0xffffff, 2));
  [[-.1, 2.6, .9], [.1, 2.05, -.5], [0, 1.5, 2.6], [.02, .95, .6]].forEach(([x, y, r], i) => { const t = put('termite', termite(), x, y, D - .02, 0, .62); t.rotation.set(Math.PI / 2, r, 0, 'ZXY'); });
  for (let i = 0; i < 7; i++) put('ant', ant(), -3.9 + i * .42, .18, 1.05 + Math.sin(i) * .14, 0, .5);
  g.add(cyl(.32, .28, .05, WHITE, [-.95, .2, 1.05]), cyl(.17, .17, .09, 0xc98f55, [-.95, .27, 1.05]));
  put('roach', roach(), 2.45, .14, -.75, -.7, .6); put('roach', roach(), 3.1, .14, -.35, -2.2, .48); put('roach', roach(), 1.95, 1.29, -1.15, -.2, .4);
  return g;
}

export function build() {
  const root = new T.Group(), bugs = {}, spots = {};
  // island
  root.add(mesh(new T.CylinderGeometry(10.6, 10.4, .55, 72), 0x79b35c, [0, -.4, .7], null, [1, 1, .72]), mesh(new T.CylinderGeometry(10.35, 9.4, 1.1, 72), 0xa9744a, [0, -1.2, .7], null, [1, 1, .72]));
  root.add(box(W * 2 + .5, .3, D * 2 + .5, 0xe2cfa9, [0, -.1, 0]));
  for (let i = 0; i < 5; i++) root.add(box(1.7 - i * .02, .1, .72, i % 2 ? 0xead3a6 : 0xf3dfb6, [0, -.1, 3.05 + i * .86], [0, (i % 2 ? 1 : -1) * .03, 0]));
  const inside = rooms(bugs); root.add(inside, roof());
  let climber; const hinge = [1, -1].map(s => { const m = new T.Group(), h = new T.Group(), f = facadeHalf(); m.scale.x = s; h.position.set(W, 0, D); f.position.x = -W; h.add(f); if (s > 0) { climber = vine(); f.add(climber); } m.add(h); root.add(m); h.userData.glass = f.userData.glass; return h; });
  const palms = [at(palm(8.4, -.9), -7.6, -.15, .2), at(palm(9.6, 1.1), 7.7, -.15, -.6), at(palm(5.6, -.7), 8.9, -.15, 2.6, .4, .85)]; root.add(...palms);
  const bushes = [at(bush(1.05), -3, -.15, 3.3), at(bush(1.05), 3, -.15, 3.3)]; root.add(...bushes);
  root.add(at(bush(.9, false), -9, -.15, 2.2), at(bush(.75, false), 6.5, -.15, 3.7));
  const crew = [at(tech(false), -6.1, -.12, 4.4, .35, .92), at(tech(true), 6, -.12, 4.9, Math.PI - .35, .9)]; root.add(...crew);
  const parade = []; for (let i = 0; i < 9; i++) { const a = at(ant(), 0, 0, 0, 0, .52); root.add(a); parade.push(a); }
  // bucket of standing water
  const pail = group(cyl(.62, .46, .95, 0x6f8fa3, [0, .47, 0]), cyl(.55, .55, .03, M(0xa8e2f3, { roughness: .1 }), [0, .93, 0]), mesh(new T.TorusGeometry(.6, .035, 8, 30, Math.PI), 0x47606f, [0, .95, 0])); root.add(at(pail, 6.7, -.13, 1.7));
  [[6.3, 1.7, 2.1, .3, .8], [7.3, 2.3, 1.7, 2.4, .65], [6.9, 3.0, 2.0, -.6, .6]].forEach(([x, y, z, r, s]) => { const m = at(mosquito(), x, y, z, r, s); m.userData.home = m.position.clone(); root.add(m); (bugs.mosq ||= []).push(m); });
  for (const k in bugs) { const v = new T.Vector3(); bugs[k].forEach(b => { b.userData.home ||= b.position.clone(); b.userData.ry = b.rotation.y; v.add(b.position); }); spots[k] = v.divideScalar(bugs[k].length); spots[k].y += .2; }
  return { root, hinge, vine: climber, palms, crew, parade, bugs, spots, bushes };
}
