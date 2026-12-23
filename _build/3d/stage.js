// The little house at the top of the homepage: palms sway, the crew sprays, ants march, the ladybug flies.
import * as T from 'three';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
import { build } from './house.js';
import { ladybug } from './models.js';
import { pack } from './pack.js';

const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, t) => a + (b - a) * t;

export function start(stage) {
  const holder = stage.querySelector('.stage-view'), canvas = document.createElement('canvas'); canvas.setAttribute('aria-hidden', 'true');
  const phone = matchMedia('(pointer: coarse)').matches, gl = new T.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
  gl.shadowMap.enabled = true; gl.shadowMap.type = T.PCFSoftShadowMap; gl.shadowMap.autoUpdate = false; gl.toneMapping = T.NeutralToneMapping;
  const scene = new T.Scene(), cam = new T.PerspectiveCamera(26, 1, 4, 140), H = build(), bug = ladybug(), { R, L, wings } = bug.userData;
  scene.add(H.root, bug); pack(scene, new Set([...H.palms.map(q => q.userData.top), ...H.crew, ...H.crew.flatMap(c => [c.userData.mist, ...c.userData.mist.children]), ...H.parade, ...H.mosquitoes, ...H.mosquitoes.flatMap(m => m.userData.wings), bug, R, L, ...wings]), new Set());
  const pm = new T.PMREMGenerator(gl); scene.environment = pm.fromScene(new RoomEnvironment(), .04).texture; pm.dispose(); scene.environmentIntensity = .4;
  const sun = new T.DirectionalLight(0xfff1d6, 2.7); sun.position.set(-10, 17, 15); sun.castShadow = true; sun.shadow.mapSize.setScalar(phone ? 1024 : 2048); sun.shadow.normalBias = .05; sun.shadow.radius = 4;
  Object.assign(sun.shadow.camera, { left: -14, right: 14, top: 14, bottom: -8, near: 2, far: 60 }); scene.add(new T.HemisphereLight(0xeaf7ff, 0xe7d3b0, 1.25), sun);

  let vw = 1, vh = 1, dpr = Math.min(devicePixelRatio || 1, phone ? 1.5 : 1.75), resize = true, warm = false, busy = false, still = false, seen = true, first = true, last = 0, slow = 0, frames = 0, n = 0;
  const ptr = new T.Vector2(), par = new T.Vector2(), v = new T.Vector3(), from = new T.Vector3();
  const curve = new T.CatmullRomCurve3([[-7, -.12, 6.6], [-4.4, -.12, 6.3], [-2, -.12, 6.1], [-.4, .02, 5], [0, .02, 3.4], [0, .1, 2.2]].map(a => new T.Vector3(...a)));
  R.rotation.set(.75, .35, 0); L.rotation.set(-.75, -.35, 0); bug.scale.setScalar(1.05); bug.rotation.z = .12;

  const frame = now => {
    busy = false; const t = now / 1000, dt = Math.min(.05, t - last || .016); last = t;
    if (resize) { resize = false; gl.setPixelRatio(dpr); gl.setSize(vw, vh, false); } // wipes the canvas, so only right before a render
    par.lerp(ptr, 1 - Math.exp(-dt * 3));
    const wide = vw > 900, tan = Math.tan(T.MathUtils.degToRad(13)), fit = (w, h) => Math.max(w / (2 * tan * vw / vh), h / (2 * tan)), d = wide ? fit(21 / .5, 15.5 / .78) : fit(18.5, 14.6 / .94), az = -.42 + par.x * .22 + Math.sin(t * .25) * .05, el = .2 + par.y * .06;
    cam.aspect = vw / vh; cam.position.set(Math.sin(az) * Math.cos(el) * d, 4 + Math.sin(el) * d, Math.cos(az) * Math.cos(el) * d); cam.lookAt(0, 4, 0); cam.setViewOffset(vw, vh, (.5 - (wide ? .75 : .5)) * vw, (.5 - (wide ? .55 : .53)) * vh, vw, vh);
    H.parade.forEach((a, i) => { const u = (t * .055 + i / H.parade.length) % 1; curve.getPointAt(u, a.position); const g = curve.getTangentAt(u, v); a.rotation.y = -Math.atan2(g.z, g.x); a.position.y += Math.abs(Math.sin(t * 16 + i)) * .025; a.scale.setScalar(.52 * clamp(Math.min(u * 12, (1 - u) * 12), .001)); });
    H.mosquitoes.forEach((m, i) => { const h = m.userData.home; m.position.set(h.x + Math.sin(t * 1.7 + i * 2) * .35, h.y + Math.sin(t * 2.6 + i) * .28, h.z + Math.cos(t * 1.3 + i) * .25); m.userData.wings.forEach((w, k) => { w.rotation.x = (k ? 1 : -1) * Math.sin(t * 60 + i) * .55; }); });
    H.crew.forEach((c, i) => { c.rotation.y = (i ? Math.PI - .35 : .35) + Math.sin(t * .9 + i) * .13; c.userData.mist.children.forEach((m, k) => { const u = (t * .9 + k / 12) % 1; m.position.set(1.65 + u * 1.3, .82 - u * u * .5 + Math.sin(k * 5) * u * .3, .3 + Math.cos(k * 3) * u * .3); m.scale.setScalar(.5 + u * 1.6); m.material.opacity = .75 * (1 - u); }); });
    H.palms.forEach((q, i) => { q.userData.top.rotation.set(Math.sin(t * .8 + i) * .035, 0, Math.sin(t * .6 + i * 2) * .045); });
    wings.forEach((w, k) => { w.rotation.x = (k ? 1 : -1) * (Math.sin(t * 55) * .5 + .1); });
    const u = t * .42; from.copy(bug.position); bug.position.set(Math.cos(u) * 6.4 + 1, 9.6 + Math.sin(u * 2.1), Math.sin(u) * 3.4 + 4.4); from.sub(bug.position); if (from.lengthSq() > 1e-5) bug.rotation.y = -Math.atan2(-from.z, -from.x);
    gl.shadowMap.needsUpdate = first || n++ % (phone ? 2 : 1) === 0; gl.render(scene, cam);
    if (first) { first = false; stage.classList.add('ready'); }
    // fewer pixels on slow phones
    if (++frames > 12) { slow = lerp(slow, dt, .08); if (slow > .035 && frames > 40 && dpr > 1) { frames = slow = 0; dpr = Math.max(1, dpr - .4); resize = true; } }
    if (!still && seen && !document.hidden) kick();
  };
  const kick = () => { if (warm && !busy) { busy = true; requestAnimationFrame(frame); } };
  const size = () => { vw = holder.clientWidth || 1; vh = holder.clientHeight || 1; resize = true; kick(); };
  if (!phone) stage.addEventListener('pointermove', e => { ptr.set(e.clientX / innerWidth * 2 - 1, 1 - e.clientY / innerHeight * 2); }, { passive: true });
  new IntersectionObserver(e => { seen = e[0].isIntersecting; if (seen && !still) kick(); }).observe(holder);
  document.addEventListener('visibilitychange', () => { if (!still) kick(); }); new ResizeObserver(size).observe(holder);
  holder.prepend(canvas); size();
  // build the shaders before the first frame so nothing freezes once the house is showing
  gl.compileAsync(scene, cam).catch(() => {}).then(() => { warm = true; kick(); });
  return { pause(x) { still = x; if (!still) kick(); } };
}
