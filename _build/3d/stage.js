// Scroll-driven dollhouse: daytime street -> front opens -> lights out -> flashlight hunt.
import * as T from 'three';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
import { build } from './house.js';
import { ladybug, eyeGlow } from './models.js';
import { pack } from './pack.js';

const lerp = (a, b, t) => a + (b - a) * t, clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), ease = t => t * t * (3 - 2 * t), span = (p, a, b) => ease(clamp((p - a) / (b - a)));

export function start(stage, ui) {
  const holder = stage.querySelector('.stage-view'), canvas = document.createElement('canvas'); canvas.setAttribute('aria-hidden', 'true');
  const gl = new T.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
  gl.shadowMap.enabled = true; gl.shadowMap.type = T.PCFSoftShadowMap; gl.toneMapping = T.NeutralToneMapping; gl.toneMappingExposure = 1;
  const scene = new T.Scene(), cam = new T.PerspectiveCamera(26, 1, 4, 140), H = build(), bug = ladybug();
  scene.add(H.root, bug); const phone = matchMedia('(pointer: coarse)').matches;
  { const bugs = Object.values(H.bugs).flat(), wings = [...H.bugs.mosq, bug].flatMap(b => b.userData.wings); pack(scene, new Set([...H.hinge, H.vine, ...H.palms, ...H.palms.map(q => q.userData.top), ...H.bushes, ...H.crew, ...H.crew.flatMap(c => [c.userData.mist, ...c.userData.mist.children]), ...H.parade, ...bugs, ...wings, bug, bug.userData.R, bug.userData.L]), new Set([eyeGlow])); }
  const pm = new T.PMREMGenerator(gl); scene.environment = pm.fromScene(new RoomEnvironment(), .04).texture; pm.dispose();
  const sky = new T.HemisphereLight(0xeaf7ff, 0xe7d3b0, 2), sun = new T.DirectionalLight(0xfff1d6, 3); sun.position.set(-10, 17, 15); sun.castShadow = true; sun.shadow.mapSize.setScalar(phone ? 1024 : 2048); sun.shadow.autoUpdate = false;
  Object.assign(sun.shadow.camera, { left: -14, right: 14, top: 14, bottom: -8, near: 2, far: 60 }); sun.shadow.normalBias = .05; sun.shadow.radius = 4;
  const torch = new T.SpotLight(0xffe6b0, 0, 0, .075, .55, 0), spill = new T.SpotLight(0xffd99a, 0, 0, .17, 1, 0); torch.castShadow = true; torch.shadow.mapSize.set(1024, 1024); torch.shadow.camera.near = 12; torch.shadow.camera.far = 70; torch.shadow.normalBias = .03;
  const bulbs = [[-2.6, 2.6, .8, 0xffd9a0], [2.5, 2.6, .8, 0xfff0cf], [-2.5, 5.8, .8, 0xffe2b5], [2.5, 5.8, .8, 0xf4fbff], [0, 8.3, .6, 0xffd08a]].map(([x, y, z, c]) => { const l = new T.PointLight(c, 0, 9, 1.4); l.position.set(x, y, z); scene.add(l); return l; });
  scene.add(sky, sun, torch, torch.target, spill, spill.target);

  const ids = ui.ids, tour = [...ids]; let vw = 1, vh = 1, dpr = Math.min(devicePixelRatio || 1, phone ? 1.5 : 1.75), p = 0, want = 0, top = 0, room = 1, resize = true, warm = false, lite = false, n = 0, nightWas = -1, heroWas = -1, free = .6, hero = stage.querySelector('.hero-copy'), active = false, still = false, lit = 0, litGoal = 0, chosen = null, tourAt = 0, tourI = 0, last = 0, slow = 0, frames = 0, first = true, busy = false;
  const aim = new T.Vector3(-3, 5, 1), goal = aim.clone(), ptr = new T.Vector2(), par = new T.Vector2(), ray = new T.Raycaster(), plane = new T.Plane(new T.Vector3(0, 0, 1), -1), v = new T.Vector3(), tag = ui.tag;
  // Resizing wipes the canvas, so it only happens inside frame(), right before a render.
  const size = () => { vw = holder.clientWidth; vh = holder.clientHeight; top = parseFloat(getComputedStyle(holder).top) || 0; room = stage.offsetHeight - vh || 1; free = clamp(1 - (stage.querySelector('.find-panel').offsetHeight + stage.querySelector('.find-ctl').offsetHeight + (parseFloat(getComputedStyle(stage.querySelector('.find-in')).paddingBottom) || 0)) / vh, .3, 1); resize = true; scroll(); };
  const scroll = () => { want = clamp((top - stage.getBoundingClientRect().top) / room * 2); /* the show finishes halfway, before the text arrives */ if (first) p = want; kick(); };

  // light follows the pointer; touch drags it while the page can still scroll vertically
  const point = e => { const r = canvas.getBoundingClientRect(); ptr.set((e.clientX - r.left) / r.width * 2 - 1, 1 - (e.clientY - r.top) / r.height * 2); if (p > .74) { active = true; chosen = null; ray.setFromCamera(ptr, cam); const hit = ray.ray.intersectPlane(plane, v); if (hit) goal.copy(hit); } kick(); };
  stage.addEventListener('pointermove', point, { passive: true }); stage.addEventListener('pointerdown', point, { passive: true });

  const curve = new T.CatmullRomCurve3([[-7, -.12, 6.6], [-4.4, -.12, 6.3], [-2, -.12, 6.1], [-.4, .02, 5], [0, .02, 3.4], [0, .1, 2.2]].map(a => new T.Vector3(...a)));
  const pose = t => {
    const wide = vw > 900, open = span(p, .22, .66), night = span(p, .34, .74), k = span(p, .12, .74), a = cam.aspect, tan = Math.tan(T.MathUtils.degToRad(13));
    const fit = (w, h) => Math.max(w / (2 * tan * a), h / (2 * tan));
    const d0 = wide ? fit(21 / .5, 15.5 / .78) : fit(19, 15 / .56), d1 = wide ? fit(12.6 / .6, 11 / .74) : fit(12.4, 10.6 / (free * .9));
    const cx = lerp(wide ? .75 : .5, wide ? .33 : .5, k), cy = lerp(wide ? .55 : .7, wide ? .55 : free * .51, k), d = lerp(d0, d1, k), sway = still ? 0 : Math.sin(t * .25) * .05;
    const az = lerp(-.42 + par.x * .22 + sway, par.x * .06, k), el = lerp(.2 + par.y * .06, .085, k), ty = lerp(4, 4.55, k);
    cam.position.set(Math.sin(az) * Math.cos(el) * d, ty + Math.sin(el) * d, Math.cos(az) * Math.cos(el) * d); cam.lookAt(0, ty, 0);
    cam.setViewOffset(vw, vh, (.5 - cx) * vw, (.5 - cy) * vh, vw, vh);
    H.hinge.forEach(h => { h.rotation.y = open * 4.62; });
    const on = Math.max(1 - night, 0), room = lit * night;
    scene.environmentIntensity = lerp(.4, .035, night) + room * .22; sky.intensity = lerp(1.25, .07, night) + room * .5; sun.intensity = lerp(2.7, .12, night); sun.color.setHex(night > .5 ? 0x9cc4ff : 0xfff1d6);
    sky.color.setHex(night > .5 ? 0xa9d2ff : 0xeaf7ff);
    bulbs.forEach(b => { b.intensity = room * 22; b.visible = lit > 0; }); const beam = night * (1 - lit); torch.intensity = beam * 7.5; spill.intensity = beam * .9; torch.visible = spill.visible = night > 0; torch.shadow.autoUpdate = beam > .02;
    eyeGlow.emissiveIntensity = beam * 1.1; if (night !== nightWas) { nightWas = night; holder.style.setProperty('--night-a', night.toFixed(3)); }
    H.bugs.termite.forEach(b => { b.visible = open > .03; });
    const away = 1 - span(p, .3, .6); [...H.bushes, ...H.crew, H.vine].forEach(o => { o.userData.s ||= o.scale.x; o.visible = away > .01; o.scale.setScalar(o.userData.s * Math.max(away, .01)); });
    return { open, night, on };
  };

  const frame = now => {
    busy = false; const t = now / 1000, dt = Math.min(.05, t - last || .016); last = t;
    // ease toward the scroll position so the camera glides between scroll events
    p = Math.abs(want - p) < .0005 ? want : lerp(p, want, 1 - Math.exp(-dt * 14)); stage.classList.toggle('at-night', p > .74);
    const fade = 1 - (vw > 900 ? span(p, .08, .26) : span(p, .26, .46)); if (hero && fade !== heroWas) { heroWas = fade; hero.style.opacity = fade.toFixed(3); } // gone before the house slides under it
    if (resize) { resize = false; gl.setPixelRatio(dpr); gl.setSize(vw, vh, false); }
    const live = p > .74, r = ui.reduced; lit = lerp(lit, litGoal, 1 - Math.exp(-dt * 7)); if (Math.abs(lit - litGoal) < .002) lit = litGoal;
    par.lerp(ptr, 1 - Math.exp(-dt * 3)); const s = pose(t); cam.updateMatrixWorld();
    if (live && !active && !chosen && !still && t > tourAt) { tourAt = t + 2.3; tourI = (tourI + 1) % tour.length; goal.copy(H.spots[tour[tourI]]); goal.y += .1; }
    if (chosen) goal.copy(H.spots[chosen]);
    aim.lerp(goal, 1 - Math.exp(-dt * (active ? 16 : 3.2)));
    torch.position.copy(cam.position).add(v.set(-5, -3.5, -4)); torch.target.position.copy(aim); spill.position.copy(torch.position); spill.target.position.copy(aim);
    // creatures
    H.parade.forEach((a, i) => { const u = ((still ? 0 : t * .055) + i / H.parade.length) % 1; curve.getPointAt(u, a.position); const g = curve.getTangentAt(u, v); a.rotation.y = -Math.atan2(g.z, g.x); a.position.y += still ? 0 : Math.abs(Math.sin(t * 16 + i)) * .025; a.scale.setScalar(.52 * clamp(Math.min(u * 12, (1 - u) * 12))); a.visible = s.open < .6; });
    if (!still) {
      const near = id => clamp(1.6 - v.copy(H.spots[id]).sub(aim).length() * .5) * (live ? 1 : 0);
      H.bugs.mosq.forEach((m, i) => { const h = m.userData.home; m.position.set(h.x + Math.sin(t * 1.7 + i * 2) * .35, h.y + Math.sin(t * 2.6 + i) * .28, h.z + Math.cos(t * 1.3 + i) * .25); m.userData.wings.forEach((w, k) => { w.rotation.x = (k ? 1 : -1) * Math.sin(t * 60 + i) * .55; }); });
      H.bugs.rat.forEach(b => { b.position.x = b.userData.home.x + Math.sin(t * .8) * .35 * near('rat'); b.rotation.z = Math.sin(t * 9) * .02; });
      H.bugs.spider.forEach(b => { b.position.y = b.userData.home.y + Math.sin(t * 1.1) * .22; b.rotation.y = b.userData.ry + Math.sin(t * .9) * .3; });
      H.bugs.termite.forEach((b, i) => { b.position.y = b.userData.home.y + Math.sin(t * 1.6 + i * 2) * .1; });
      H.bugs.ant.forEach((b, i) => { b.position.x = b.userData.home.x + ((t * .22) % .42); b.position.y = b.userData.home.y + Math.abs(Math.sin(t * 14 + i)) * .02; });
      H.bugs.bed.forEach((b, i) => { b.rotation.y = b.userData.ry + Math.sin(t * .8 + i * 2) * .35; });
      H.crew.forEach((c, i) => { c.rotation.y = (i ? Math.PI - .35 : .35) + Math.sin(t * .9 + i) * .13; c.userData.mist.children.forEach((m, k) => { const u = (t * .9 + k / 12) % 1; m.position.set(1.65 + u * 1.3, .82 - u * u * .5 + Math.sin(k * 5) * u * .3, .3 + Math.cos(k * 3) * u * .3); m.scale.setScalar(.5 + u * 1.6); m.material.opacity = .75 * (1 - u); }); });
      H.palms.forEach((q, i) => { q.userData.top.rotation.set(Math.sin(t * .8 + i) * .035, 0, Math.sin(t * .6 + i * 2) * .045); });
      bug.userData.wings.forEach((w, k) => { w.rotation.x = (k ? 1 : -1) * (Math.sin(t * 55) * .5 + .1); });
    }
    // roaches run when the lights come on
    H.bugs.roach.forEach((b, i) => { const h = b.userData.home, q = ease(clamp(lit * 1.25 - i * .1)); b.position.set(lerp(h.x, 3.45, q), h.y, lerp(h.z, -1.9, q)); b.rotation.y = lerp(b.userData.ry, 2.3, clamp(q * 3)) + (still ? 0 : Math.sin(t * 3 + i) * .08); b.scale.setScalar([.6, .48, .4][i] * (1 - clamp(q * 4 - 3))); });
    const { R, L } = bug.userData; R.rotation.set(.75, .35, 0); L.rotation.set(-.75, -.35, 0);
    const u = still ? 1.1 : t * .42, day = v.set(Math.cos(u) * 6.4 + 1, 9.6 + Math.sin(u * 2.1) * 1, Math.sin(u) * 3.4 + 4.4).clone(), q = span(p, .45, .74), rest = new T.Vector3(aim.x - 1.5, aim.y + 1.25 + (still ? 0 : Math.sin(t * 2.4) * .15), 4.4), from = bug.position.clone();
    bug.position.lerpVectors(day, rest, q); bug.scale.setScalar(lerp(1.05, .42, q)); const mv = bug.position.clone().sub(from); if (mv.lengthSq() > 1e-5 && q < .5) bug.rotation.y = -Math.atan2(mv.z, mv.x); else if (q >= .5) bug.rotation.y = lerp(bug.rotation.y, -.75, .1); bug.rotation.z = .12;

    // did the light land on someone?
    let best = null, bd = Math.max(42, vw * .038); const L2 = [];
    ids.forEach(id => { v.copy(H.spots[id]).project(cam); L2[id] = [(v.x + 1) / 2 * vw, (1 - v.y) / 2 * vh]; });
    if (live && (active || chosen)) { v.copy(aim).project(cam); const ax = (v.x + 1) / 2 * vw, ay = (1 - v.y) / 2 * vh; ids.forEach(id => { const e = Math.hypot(L2[id][0] - ax, L2[id][1] - ay); if (e < bd) { bd = e; best = id; } }); if (best && (!chosen || best === chosen)) ui.found(best); if (chosen && best !== chosen) best = null; }
    const show = live && best; tag.classList.toggle('on', !!show); if (show) { if (tag.textContent !== ui.names[best]) tag.textContent = ui.names[best]; tag.style.transform = `translate(${clamp(L2[best][0], 70, vw - 70)}px,${L2[best][1] - Math.max(34, vw * .035)}px) translate(-50%,-100%)`; }

    n++; sun.shadow.needsUpdate = still || n % (s.night === 1 ? 6 : lite ? 3 : phone ? 2 : 1) === 0 || first;
    gl.render(scene, cam);
    if (first) { first = false; stage.classList.add('ready'); }
    // step quality down on slow phones
    if (++frames > 12) { slow = lerp(slow, dt, .08); if (slow > .035 && frames > 40) { frames = 0; slow = 0; if (dpr > 1) { dpr = Math.max(1, dpr - .4); resize = true; } else lite = true; } }
    if (!still && seen && !document.hidden) kick();
    else if (p !== want || Math.abs(lit - litGoal) > .001 || aim.distanceTo(goal) > .02) kick();
  };
  let seen = true; const kick = () => { if (warm && !busy) { busy = true; requestAnimationFrame(frame); } };
  new IntersectionObserver(e => { seen = e[0].isIntersecting; if (seen) kick(); }).observe(stage);
  document.addEventListener('visibilitychange', kick); addEventListener('scroll', scroll, { passive: true }); new ResizeObserver(size).observe(holder);
  holder.prepend(canvas); size();
  // Day, flashlight and lights-on each need their own shaders. Build all three before showing
  // anything, otherwise the page freezes the moment the flashlight first comes on.
  (async () => {
    try {
    const hidden = []; scene.traverse(o => { if (!o.visible) { hidden.push(o); o.visible = true; } });
    gl.setSize(64, 64, false);
    for (const [at, on] of [[1, 1], [1, 0], [0, 0]]) { p = at; lit = on; pose(0); scene.traverse(o => { if (!o.isLight) { o.visible = true; o.frustumCulled = false; } }); await gl.compileAsync(scene, cam); sun.shadow.needsUpdate = true; gl.render(scene, cam); }
    scene.traverse(o => { o.frustumCulled = true; }); hidden.forEach(o => { o.visible = false; });
    } catch (e) { console.warn('3D warm-up skipped', e); }
    p = want; lit = litGoal; resize = true; warm = true; kick();
  })();
  return { choose(id) { chosen = id; active = false; kick(); }, lights(on) { litGoal = on ? 1 : 0; kick(); }, pause(x) { still = x; kick(); }, get p() { return p; } };
}
