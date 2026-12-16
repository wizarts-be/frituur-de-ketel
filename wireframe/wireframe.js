// Wireframe-gedrag: annotaties, gsm-menu, open/gesloten, menu zoeken, lightbox.
(() => {
  const body = document.body;

  // Annotaties aan/uit, onthouden over pagina's heen
  const t = document.getElementById('toggle-notes');
  const saved = localStorage.getItem('wf-notes');
  if (saved !== null) { t.checked = saved === '1'; }
  body.classList.toggle('show-notes', t.checked);
  t.addEventListener('change', () => { body.classList.toggle('show-notes', t.checked); localStorage.setItem('wf-notes', t.checked ? '1' : '0'); });

  // Gsm-menu
  const mb = document.querySelector('.menu-btn'), list = document.getElementById('nav-list');
  mb.addEventListener('click', () => { const open = list.classList.toggle('open'); mb.setAttribute('aria-expanded', open); mb.textContent = open ? 'Sluit' : 'Menu'; });

  // Open of gesloten. Uren van de oude site; do/vr zijn onzeker (open punt 2).
  const H = { 1: [12, 21], 2: [12, 21], 3: [12, 21], 4: [12, 21], 5: [13, 21] };
  const names = ['zondag', 'maandag', 'dinsdag', 'woensdag', 'donderdag', 'vrijdag', 'zaterdag'];
  const now = new Date(), d = now.getDay(), h = now.getHours() + now.getMinutes() / 60;
  let msg;
  if (H[d] && h >= H[d][0] && h < H[d][1]) msg = `Nu open tot ${H[d][1]}:00`;
  else if (H[d] && h < H[d][0]) msg = `Vandaag open vanaf ${H[d][0]}:00`;
  else { let n = d; for (let i = 1; i <= 7; i++) { n = (d + i) % 7; if (H[n]) break; }
    msg = `Gesloten · ${n === (d + 1) % 7 ? 'morgen' : names[n]} open vanaf ${H[n][0]}:00`; }
  document.querySelectorAll('.js-status').forEach(el => { el.textContent = msg; });
  document.querySelectorAll('.hours.js-today tr').forEach(tr => { if (+tr.dataset.day === d) tr.classList.add('today'); });

  // Menu zoeken
  const s = document.getElementById('menu-search');
  if (s) s.addEventListener('input', () => {
    const q = s.value.trim().toLowerCase(); let any = false;
    document.querySelectorAll('.menu-cat').forEach(cat => {
      let hit = 0;
      cat.querySelectorAll('.dish').forEach(li => { const ok = !q || li.dataset.search.includes(q); li.hidden = !ok; if (ok) hit++; });
      cat.hidden = !hit; if (hit) any = true;
    });
    document.querySelector('.noresult').hidden = any;
  });

  // Lightbox
  const lb = document.getElementById('lightbox');
  if (lb) {
    const tiles = [...document.querySelectorAll('.tile')]; let i = 0;
    const show = k => { i = (k + tiles.length) % tiles.length; document.getElementById('lb-cap').textContent = 'Foto: ' + tiles[i].dataset.label + ' (met alt-tekst)'; document.getElementById('lb-count').textContent = `${i + 1} / ${tiles.length}`; };
    tiles.forEach((b, k) => b.addEventListener('click', () => { show(k); lb.showModal(); }));
    lb.addEventListener('click', ev => { const a = ev.target.dataset.lb; if (!a) return; a === 'close' ? lb.close() : show(i + +a); });
    lb.addEventListener('keydown', ev => { if (ev.key === 'ArrowRight') show(i + 1); if (ev.key === 'ArrowLeft') show(i - 1); });
  }
})();
