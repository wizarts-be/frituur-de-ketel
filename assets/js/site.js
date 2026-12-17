/* Frituur De Ketel: status, gsm-menu, onthullen, van het huis, kaartrail. */
(() => {
  const d = document, root = d.documentElement;

  // Uren (0 = maandag). Moet gelijk blijven met build.py.
  const UREN = [[12, 21], [12, 21], [12, 21], [12, 21], [13, 21], null, null];
  const DAG = ['maandag', 'dinsdag', 'woensdag', 'donderdag', 'vrijdag', 'zaterdag', 'zondag'];
  function nu() {
    const q = new URLSearchParams(location.search).get('nu'); // test: ?nu=2026-12-17T12:30
    const t = q ? new Date(q) : new Date();
    const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', {timeZone: 'Europe/Brussels', weekday: 'short', hour: 'numeric', minute: 'numeric', hourCycle: 'h23'})
      .formatToParts(t).map(x => [x.type, x.value]));
    return {dag: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'].indexOf(p.weekday), uur: +p.hour + (+p.minute) / 60};
  }
  function status() {
    const {dag, uur} = nu(), u = UREN[dag];
    if (u && uur >= u[0] && uur < u[1]) return `Nu open, tot ${u[1]} uur.`;
    if (u && uur < u[0]) return `Vandaag open van ${u[0]} tot ${u[1]} uur.`;
    for (let i = 1; i <= 7; i++) {
      const k = (dag + i) % 7;
      if (UREN[k]) return `Nu gesloten. ${i === 1 ? 'Morgen' : DAG[k][0].toUpperCase() + DAG[k].slice(1)} open vanaf ${UREN[k][0]} uur.`;
    }
  }
  d.querySelectorAll('[data-status]').forEach(el => el.textContent = status());
  const uren = d.querySelector('[data-uren]');
  if (uren) {
    const {dag} = nu();
    uren.querySelectorAll('li').forEach(li => { if (li.dataset.dagen.split(',').includes(String(dag))) li.classList.add('vandaag'); });
  }

  // nav: transparant zolang de held onder de nav zit
  const nav = d.querySelector('[data-nav]'), held = d.querySelector('.held');
  if (nav && held) {
    nav.classList.add('op-held');
    new IntersectionObserver(([e]) => nav.classList.toggle('op-held', e.isIntersecting),
      {rootMargin: `-${nav.offsetHeight + 1}px 0px 0px 0px`}).observe(held);
  }

  // gsm-menu
  const knop = d.querySelector('[data-menuknop]'), gsm = d.querySelector('[data-gsm]');
  if (knop && gsm) {
    const zet = open => { knop.setAttribute('aria-expanded', open); gsm.hidden = !open; knop.textContent = open ? 'Sluit' : 'Menu'; root.style.overflow = open ? 'hidden' : ''; };
    knop.addEventListener('click', () => zet(gsm.hidden));
    gsm.addEventListener('click', e => { if (e.target.closest('a')) zet(false); });
    d.addEventListener('keydown', e => { if (e.key === 'Escape' && !gsm.hidden) { zet(false); knop.focus(); } });
  }

  // onthullen
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); }
  }), {rootMargin: '0px 0px -10% 0px'});
  d.querySelectorAll('.reveal, .cirkel').forEach(el => io.observe(el));

  // van het huis: tab wisselt gerecht, foto en achtergrondkleur
  const sectie = d.querySelector('[data-huis-sectie]');
  const tabs = [...d.querySelectorAll('[data-huis]')];
  tabs.forEach(b => b.addEventListener('click', () => {
    const i = b.dataset.huis;
    tabs.forEach(t => t.setAttribute('aria-selected', String(t === b)));
    d.querySelectorAll('[data-hi]').forEach(x => x.hidden = x.dataset.hi !== i);
    d.querySelectorAll('[data-hb]').forEach(x => x.classList.toggle('is-aan', x.dataset.hb === i));
    sectie.style.setProperty('--kleur', b.dataset.kleur);
  }));
  tabs.forEach((b, i) => b.addEventListener('keydown', e => {
    const n = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
    if (n) { const t = tabs[(i + n + tabs.length) % tabs.length]; t.focus(); t.click(); }
  }));

  // kaart: op gsm dicht te klappen, op desktop open met een rail die meeloopt
  const rubs = [...d.querySelectorAll('[data-rub]')], smal = matchMedia('(max-width: 800px)');
  const stand = () => rubs.forEach((r, i) => r.open = !smal.matches || i === 0);
  stand(); smal.addEventListener('change', stand);
  rubs.forEach(r => r.querySelector('summary').addEventListener('click', e => { if (!smal.matches) e.preventDefault(); }));
  const rail = [...d.querySelectorAll('[data-rail]')];
  if (rail.length) {
    const rio = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) rail.forEach(a => a.classList.toggle('is-hier', a.dataset.rail === e.target.id.slice(2)));
    }), {rootMargin: '-35% 0px -60% 0px'});
    rubs.forEach(r => rio.observe(r));
  }

  const klaar = () => requestAnimationFrame(() => root.classList.add('geladen'));
  (d.fonts && d.fonts.ready ? Promise.race([d.fonts.ready, new Promise(r => setTimeout(r, 800))]) : Promise.resolve()).then(klaar);
})();
