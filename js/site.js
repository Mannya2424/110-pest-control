(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], root = document.documentElement;
  const year = $('#year'); if (year) year.textContent = new Date().getFullYear();

  // phone menu
  const mb = $('.menu-btn'), nav = $('#nav');
  const menu = open => { mb.setAttribute('aria-expanded', open); root.classList.toggle('menu-open', open); };
  mb.addEventListener('click', () => menu(mb.getAttribute('aria-expanded') !== 'true'));
  nav.addEventListener('click', e => { if (e.target.closest('a')) menu(false); });
  addEventListener('keydown', e => { if (e.key === 'Escape' && root.classList.contains('menu-open')) { menu(false); mb.focus(); } });

  // /contact/?pest=roaches preselects the form
  const want = new URLSearchParams(location.search).get('pest'), opt = want && $$('.quote option').find(o => o.dataset.key === want); if (opt) opt.selected = true;

  // things that play once when they scroll into view
  if ('IntersectionObserver' in window) { const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('seen'); io.unobserve(e.target); } }), { threshold: .4 }); $$('.over').forEach(x => io.observe(x)); } else $$('.over').forEach(x => x.classList.add('seen'));

  // ---------- the house ----------
  const stage = $('#stage'); if (!stage) return;
  const L = JSON.parse(stage.dataset.labels), found = new Set(), score = $('.score b', stage), done = $('.done', stage), sw = $('.switch', stage), pause = $('.pause', stage); let shown = null, api = null, lights = false;
  const show = id => { if (id === shown) return; shown = id; $$('.pest', stage).forEach(p => p.classList.toggle('on', p.dataset.pest === id)); $$('.chips button', stage).forEach(b => b.setAttribute('aria-pressed', b.dataset.pick === id)); };
  const find = id => { show(id); if (!found.has(id)) { found.add(id); score.textContent = found.size; $$(`[data-pick="${id}"]`, stage).forEach(b => b.classList.add('got')); if (found.size === 7) done.hidden = false; } };
  stage.addEventListener('click', e => { const b = e.target.closest('[data-pick]'); if (b) { find(b.dataset.pick); api && api.choose(b.dataset.pick); } });
  sw.addEventListener('click', () => { lights = !lights; sw.setAttribute('aria-pressed', lights); sw.textContent = lights ? L.off : L.on; stage.classList.toggle('lit', lights); api && api.lights(lights); });
  const flat = () => root.classList.remove('is3d');
  if (!root.classList.contains('is3d')) return;
  const go = () => import(new URL('stage.js', document.querySelector('script[src*="site.js"]').src).href).then(m => {
    api = m.start(stage, { ids: Object.keys(L.names), names: L.names, tag: $('.tag', stage), found: find, reduced: false });
    let still = false; pause.hidden = false; pause.addEventListener('click', () => { still = !still; pause.textContent = still ? L.play : L.pause; api.pause(still); });
  }).catch(e => { console.warn('3D unavailable', e); flat(); });
  const idle = window.requestIdleCallback || (f => setTimeout(f, 200)); document.readyState === 'complete' ? idle(go) : addEventListener('load', () => idle(go));
})();
