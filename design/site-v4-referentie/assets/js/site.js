/* Frituur De Ketel: status, nav, onthullingen, strook, doodles, huisspecialiteiten. */
(() => {
  const d = document, root = d.documentElement;
  const rustig = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Uren (0 = maandag). Moet gelijk blijven met build.py.
  const UREN = [[12, 21], [12, 21], [12, 21], [12, 21], [13, 21], null, null];
  const DAG = ['maandag', 'dinsdag', 'woensdag', 'donderdag', 'vrijdag', 'zaterdag', 'zondag'];
  function nu() {
    const q = new URLSearchParams(location.search).get('nu'); // test: ?nu=2026-12-17T12:30
    const t = q ? new Date(q) : new Date();
    const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', {timeZone: 'Europe/Brussels', weekday: 'short', hour: 'numeric', minute: 'numeric', hourCycle: 'h23'})
      .formatToParts(t).map(x => [x.type, x.value]));
    const dag = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'].indexOf(p.weekday);
    return {dag, uur: +p.hour + (+p.minute) / 60};
  }
  function status() {
    const {dag, uur} = nu(), u = UREN[dag];
    if (u && uur >= u[0] && uur < u[1]) return `Nu open tot ${u[1]} uur`;
    if (u && uur < u[0]) return `Vandaag open van ${u[0]} tot ${u[1]} uur`;
    for (let i = 1; i <= 7; i++) {
      const k = (dag + i) % 7;
      if (UREN[k]) return `Nu gesloten, ${i === 1 ? 'morgen' : DAG[k]} open vanaf ${UREN[k][0]} uur`;
    }
  }
  const band = d.querySelector('[data-status]');
  if (band) {
    const s = status(), html = [s, s, s, s, s, s].map(x => `<span>${x}</span>`).join('');
    band.innerHTML = html;
  }
  const uren = d.querySelector('[data-uren]');
  if (uren) {
    const {dag} = nu();
    uren.querySelectorAll('li').forEach(li => { if (li.dataset.dagen.split(',').includes(String(dag))) li.classList.add('vandaag'); });
  }

  // nav
  const nav = d.querySelector('[data-nav]');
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
  }), {rootMargin: '0px 0px -12% 0px'});
  d.querySelectorAll('.reveal, [data-kantel]').forEach(el => io.observe(el));

  // kaart: op gsm dicht te klappen, op desktop altijd open
  const rubs = [...d.querySelectorAll('[data-rub]')], smal = matchMedia('(max-width: 700px)');
  function rubStand() { rubs.forEach((r, i) => r.open = !smal.matches || i === 0); }
  rubStand(); smal.addEventListener('change', rubStand);
  rubs.forEach(r => r.querySelector('summary').addEventListener('click', e => { if (!smal.matches) e.preventDefault(); }));
  d.querySelectorAll('a[href^="#k-"]').forEach(a => a.addEventListener('click', () => { const t = d.querySelector(a.getAttribute('href')); if (t) t.open = true; }));

  // huisspecialiteiten
  const tabs = d.querySelectorAll('[data-special]');
  tabs.forEach(b => b.addEventListener('click', () => {
    const i = b.dataset.special;
    tabs.forEach(t => t.setAttribute('aria-selected', t === b));
    d.querySelectorAll('[data-sp]').forEach(x => x.hidden = x.dataset.sp !== i);
    d.querySelectorAll('[data-spb]').forEach(x => x.classList.toggle('is-aan', x.dataset.spb === i));
  }));

  // slotzin vult precies de breedte
  const slot = d.querySelector('.slot');
  function vul() {
    if (!slot) return;
    slot.style.fontSize = '';
    const beschikbaar = slot.parentElement.clientWidth - parseFloat(getComputedStyle(slot.parentElement).paddingLeft) * 2;
    const f = parseFloat(getComputedStyle(slot).fontSize);
    slot.style.fontSize = (f * beschikbaar / slot.scrollWidth) + 'px';
  }
  addEventListener('resize', vul);
  if (d.fonts) d.fonts.ready.then(vul); else vul();

  // laden
  const klaar = () => requestAnimationFrame(() => root.classList.add('geladen'));
  (d.fonts && d.fonts.ready ? Promise.race([d.fonts.ready, new Promise(r => setTimeout(r, 900))]) : Promise.resolve()).then(klaar);

  if (rustig) return;

  // strook schuift mee met scrollen, doodles bewegen mee met muis en scroll
  const strook = d.querySelector('[data-strook]'), rail = strook && strook.firstElementChild;
  const dds = [...d.querySelectorAll('[data-d]')];
  let mx = 0, my = 0, tik = false;
  addEventListener('pointermove', e => { mx = e.clientX / innerWidth - .5; my = e.clientY / innerHeight - .5; vraag(); }, {passive: true});
  addEventListener('scroll', vraag, {passive: true});
  addEventListener('resize', vraag);
  function vraag() { if (!tik) { tik = true; requestAnimationFrame(teken); } }
  function teken() {
    tik = false;
    const y = scrollY;
    if (nav) nav.classList.toggle('is-weg', y > 40);
    if (rail) {
      const r = strook.getBoundingClientRect();
      const p = Math.min(1, Math.max(0, (innerHeight - r.top) / (innerHeight + r.height)));
      const max = Math.max(0, rail.scrollWidth - innerWidth);
      rail.style.transform = `translate3d(${-p * max}px,0,0)`;
    }
    if (y < innerHeight * 1.2) dds.forEach(el => {
      const k = parseFloat(el.dataset.d);
      el.style.transform = `translate3d(${mx * 26 * k}px,${my * 20 * k - y * .12 * k}px,0)`;
    });
  }
  teken();
})();
