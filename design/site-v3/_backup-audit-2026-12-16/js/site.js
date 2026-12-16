/* Frituur De Ketel, site v3
   1. Openingsstatus in Belgische tijd, als tekst. Test met ?nu=2026-12-18T20:45.
   2. Haarlijn onder de kop zodra je scrolt.
   4. Kaart: actieve rubriek in de balk.
   5. Allergenen: filter met vakjes.
   6. ?bronnen=1: bibliotheek-ID per sectie (enkel voor review). */
(function () {
  "use strict";
  var doc = document;
  var rustig = matchMedia("(prefers-reduced-motion: reduce)").matches;

  // ---------- 1. status ----------
  var UREN = { 1: [12, 21], 2: [12, 21], 3: [12, 21], 4: [12, 21], 5: [13, 21] };
  var DAG = ["zondag", "maandag", "dinsdag", "woensdag", "donderdag", "vrijdag", "zaterdag"];

  function nu() {
    var q = /[?&]nu=(\d{4})-(\d\d)-(\d\d)T(\d\d):(\d\d)/.exec(location.search);
    if (q) {
      var d = new Date(Date.UTC(+q[1], +q[2] - 1, +q[3]));
      return { dag: d.getUTCDay(), min: +q[4] * 60 + +q[5] };
    }
    var p = {};
    new Intl.DateTimeFormat("en-GB", { timeZone: "Europe/Brussels", weekday: "short", hour: "2-digit", minute: "2-digit", hourCycle: "h23" })
      .formatToParts(new Date()).forEach(function (x) { p[x.type] = x.value; });
    return { dag: { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 }[p.weekday], min: +p.hour * 60 + +p.minute };
  }

  function status() {
    var n = nu(), u = UREN[n.dag];
    if (u && n.min >= u[0] * 60 && n.min < u[1] * 60) {
      var rest = u[1] * 60 - n.min;
      if (rest <= 30) return { dag: n.dag, kop: "<b>Nog open</b> tot " + u[1] + "u", zin: "Nog " + rest + " minuten open, tot " + u[1] + "u.", tray: "<b>Nog open</b>tot " + u[1] + "u" };
      return { dag: n.dag, kop: "<b>Open</b> tot " + u[1] + "u", zin: "Vandaag open tot " + u[1] + "u.", tray: "<b>Nu open</b>tot " + u[1] + "u" };
    }
    if (u && n.min < u[0] * 60) {
      return { dag: n.dag, kop: "Vandaag open om " + u[0] + "u", zin: "Vandaag open van " + u[0] + " tot " + u[1] + "u.", tray: "<b>Vandaag open</b>van " + u[0] + " tot " + u[1] + "u" };
    }
    for (var i = 1; i <= 7; i++) {
      var d = (n.dag + i) % 7;
      if (UREN[d]) {
        var w = i === 1 ? "morgen" : DAG[d];
        return { dag: n.dag, kop: "Gesloten, " + w + " vanaf " + UREN[d][0] + "u",
          zin: "Nu gesloten. " + (i === 1 ? "Morgen" : "Op " + w) + " open vanaf " + UREN[d][0] + "u.",
          tray: "<b>Gesloten</b>" + w + " vanaf " + UREN[d][0] + "u" };
      }
    }
  }

  function toonStatus() {
    var s = status();
    if (!s) return;
    doc.querySelectorAll('[data-status="kop"]').forEach(function (el) { el.innerHTML = s.kop; });
    doc.querySelectorAll('[data-status="tray"]').forEach(function (el) { el.innerHTML = s.tray; });
    doc.querySelectorAll('[data-status="zaak"]').forEach(function (el) { el.textContent = s.zin; });
    doc.querySelectorAll("tr[data-dag]").forEach(function (tr) {
      tr.classList.toggle("is-vandaag", +tr.getAttribute("data-dag") === s.dag);
    });
  }
  toonStatus();
  setInterval(toonStatus, 30000);

  // ---------- 2. kop ----------
  var kop = doc.querySelector(".kop"), wacht = false;
  function scrol() {
    wacht = false;
    if (kop) kop.classList.toggle("is-gescrold", scrollY > 4);
    if (balkActief) balkActief();
  }
  addEventListener("scroll", function () { if (!wacht) { wacht = true; requestAnimationFrame(scrol); } }, { passive: true });

  // home: geen tweede bestelknop in de kop zolang de hero in beeld is
  var held = doc.querySelector(".held");
  if (held && "IntersectionObserver" in window && matchMedia("(min-width: 900px)").matches) {
    doc.body.classList.add("held-in-beeld");
    new IntersectionObserver(function (es) {
      doc.body.classList.toggle("held-in-beeld", es[0].isIntersecting);
    }, { rootMargin: "-64px 0px 0px 0px", threshold: 0.25 }).observe(held);
  }

  // ---------- 4. rubriekbalk ----------
  var balk = doc.querySelector(".rubriekbalk"), balkActief = null;
  if (balk) {
    var lk = [], cur = null;
    balk.querySelectorAll("a").forEach(function (a) {
      var s = doc.getElementById(a.getAttribute("href").slice(1));
      if (s) lk.push([a, s]);
    });
    balkActief = function () {
      var grens = balk.getBoundingClientRect().bottom + 120, nieuw = null;
      lk.forEach(function (x) { if (x[1].getBoundingClientRect().top <= grens) nieuw = x; });
      if (nieuw === cur) return;
      if (cur) cur[0].removeAttribute("aria-current");
      cur = nieuw;
      if (!cur) return;
      var a = cur[0], ul = a.parentNode.parentNode;
      a.setAttribute("aria-current", "true");
      if (a.offsetLeft < ul.scrollLeft || a.offsetLeft + a.offsetWidth > ul.scrollLeft + ul.clientWidth) {
        ul.scrollTo({ left: Math.max(0, a.offsetLeft - 24), behavior: rustig ? "auto" : "smooth" });
      }
    };
  }
  scrol();

  // ---------- 5. allergenenfilter ----------
  var vakjes = doc.querySelectorAll(".vakjes input");
  if (vakjes.length) {
    var tekst = doc.querySelector("[data-stand-tekst]"), standaard = tekst.innerHTML;
    var verberg = doc.querySelector("[data-verberg]"), wis = doc.querySelector("[data-wis]");
    var tabellen = doc.querySelector(".altabellen"), rijen = doc.querySelectorAll(".altabel tbody tr");
    function filter() {
      var gekozen = [];
      vakjes.forEach(function (v) { if (v.checked) gekozen.push(v.value); });
      var zonder = 0, bevat = 0, vraag = 0;
      rijen.forEach(function (tr) {
        var al = tr.getAttribute("data-al"), vlag = tr.querySelector(".prod__vlag");
        tr.classList.remove("is-bevat", "is-vraag-hit");
        vlag.hidden = true;
        if (!gekozen.length) return;
        if (al === "?") { vraag++; tr.classList.add("is-vraag-hit"); return; }
        var l = al.split(" "), hit = gekozen.filter(function (g) { return l.indexOf(g) > -1; });
        if (hit.length) {
          bevat++; tr.classList.add("is-bevat");
          vlag.hidden = false; vlag.textContent = "Bevat " + hit.join(", ");
        } else { zonder++; }
      });
      wis.hidden = !gekozen.length;
      tabellen.classList.toggle("is-verborgen", verberg.checked && gekozen.length > 0);
      if (!gekozen.length) { tekst.innerHTML = standaard; return; }
      tekst.innerHTML = "<b>" + zonder + " zonder " + gekozen.join(", ") + "</b>, " + bevat +
        (bevat === 1 ? " bevat het" : " bevatten het") + ", van " + vraag + " weten we het niet zeker." + (verberg.checked ? " Je ziet alleen de " + zonder + " zonder." : "");
    }
    vakjes.forEach(function (v) { v.addEventListener("change", filter); });
    verberg.addEventListener("change", filter);
    wis.addEventListener("click", function () {
      vakjes.forEach(function (v) { v.checked = false; });
      filter();
      vakjes[0].focus();
    });
  }

  // ---------- 6. bronnen (review) ----------
  if (/[?&]bronnen=1/.test(location.search)) {
    var BIB = window.BIB || {}, lib = window.LIBPAD || "";
    doc.querySelectorAll("[data-section]").forEach(function (s) {
      var ids = [s.getAttribute("data-section")].concat((s.getAttribute("data-section-extra") || "").split(" ").filter(Boolean));
      var b = doc.createElement("div"); b.className = "bron"; b.setAttribute("aria-hidden", "true");
      b.innerHTML = ids.map(function (id, i) {
        var x = BIB[id] || { naam: "?", site: "" };
        return (i === 0 && x.img ? '<img src="' + lib + x.img + '" alt="">' : "") + "<b>" + id + "</b> " + x.naam + " (" + x.site + ")";
      }).join("<br>");
      s.prepend(b);
    });
  }
})();
