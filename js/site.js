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
  const pause = $('.pause', stage);
  const flat = () => root.classList.remove('is3d');
  if (!root.classList.contains('is3d')) return;
  const go = () => import(new URL('stage.js', document.querySelector('script[src*="site.js"]').src).href).then(m => {
    const api = m.start(stage); let still = false; pause.hidden = false; pause.addEventListener('click', () => { still = !still; pause.textContent = still ? stage.dataset.play : stage.dataset.pause; api.pause(still); });
  }).catch(e => { console.warn('3D unavailable', e); flat(); });
  const idle = window.requestIdleCallback || (f => setTimeout(f, 200)); document.readyState === 'complete' ? idle(go) : addEventListener('load', () => idle(go));
})();
