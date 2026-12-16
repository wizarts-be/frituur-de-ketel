/* Frituur De Ketel, site v2
   1. Openingsstatus in Belgische tijd, als tekst (geen stip). Test met ?nu=2026-12-18T20:45.
   2. Home: bestelknop in de kop pas na de hero.
   3. Onthulling bij scrollen (zin, van het huis), eenmalig.
   4. Kaart-index: voorbeeldfoto wisselt bij hover en focus.
   5. Kaart: actieve rubriek in de balk.
   6. Allergenen: filter.
   7. ?bronnen=1: bibliotheek-ID per sectie (review). */
(function () {
  "use strict";
  var doc = document;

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
      if (rest <= 30) return { dag: n.dag, kop: "<b>Nog open</b> tot " + u[1] + "u",
        lang: "Nog " + rest + " minuten open, tot " + u[1] + "u.", tray: "<b>Nog open</b>tot " + u[1] + "u" };
      return { dag: n.dag, kop: "<b>Open</b> tot " + u[1] + "u", lang: "Vandaag open tot " + u[1] + "u.",
        tray: "<b>Nu open</b>tot " + u[1] + "u" };
    }
    if (u && n.min < u[0] * 60) {
      return { dag: n.dag, kop: "<b>Gesloten</b>, open om " + u[0] + "u", lang: "Vandaag open van " + u[0] + " tot " + u[1] + "u.",
        tray: "<b>Vandaag open</b>van " + u[0] + " tot " + u[1] + "u" };
    }
    for (var i = 1; i <= 7; i++) {
      var d = (n.dag + i) % 7;
      if (UREN[d]) {
        var w = i === 1 ? "morgen" : DAG[d];
        return { dag: n.dag, kop: "<b>Gesloten</b>, " + w + " vanaf " + UREN[d][0] + "u",
          lang: "Nu gesloten. " + (i === 1 ? "Morgen" : "Op " + w) + " open vanaf " + UREN[d][0] + "u.",
          tray: "<b>Gesloten</b>" + w + " vanaf " + UREN[d][0] + "u" };
      }
    }
  }

  function toonStatus() {
    var s = status();
    if (!s) return;
    doc.querySelectorAll('[data-status="kop"]').forEach(function (el) { el.innerHTML = s.kop; });
    doc.querySelectorAll('[data-status="tray"]').forEach(function (el) { el.innerHTML = s.tray; });
    doc.querySelectorAll('[data-status="held"]').forEach(function (el) { el.innerHTML = "<b>" + s.lang + "</b>"; });
    doc.querySelectorAll('[data-status="zaak"]').forEach(function (el) { el.textContent = s.lang; });
    doc.querySelectorAll("tr[data-dag]").forEach(function (tr) {
      tr.classList.toggle("is-vandaag", +tr.getAttribute("data-dag") === s.dag);
    });
  }
  toonStatus();
  setInterval(toonStatus, 30000);

  var io = "IntersectionObserver" in window;

  // ---------- 2. home: kopknop ----------
  var held = doc.querySelector(".held");
  if (held && io) {
    doc.body.classList.add("held-in-beeld");
    new IntersectionObserver(function (es) {
      es.forEach(function (x) { doc.body.classList.toggle("held-in-beeld", x.isIntersecting); });
    }, { rootMargin: "-56px 0px 0px 0px", threshold: 0.12 }).observe(held);
  }

  // ---------- 3. onthulling ----------
  var rev = doc.querySelectorAll("[data-reveal], [data-reveal-list]");
  if (io) {
    var ro = new IntersectionObserver(function (es) {
      es.forEach(function (x) {
        if (x.isIntersecting) { x.target.classList.add("is-in"); ro.unobserve(x.target); }
      });
    }, { rootMargin: "0px 0px -15% 0px" });
    rev.forEach(function (el) { ro.observe(el); });
  } else {
    rev.forEach(function (el) { el.classList.add("is-in"); });
  }

  // ---------- 4. kaart-index ----------
  var fotos = doc.querySelectorAll(".index__foto");
  doc.querySelectorAll(".index__lijst a[data-foto]").forEach(function (a) {
    function aan() {
      var i = a.getAttribute("data-foto");
      fotos.forEach(function (f) { f.classList.toggle("is-aan", f.getAttribute("data-i") === i); });
    }
    a.addEventListener("mouseenter", aan);
    a.addEventListener("focus", aan);
  });

  // ---------- 5. rubriekbalk ----------
  var balk = doc.querySelector(".rubriekbalk");
  if (balk) {
    var lk = [];
    balk.querySelectorAll("a").forEach(function (a) {
      var sec = doc.getElementById(a.getAttribute("href").slice(1));
      if (sec) lk.push([a, sec]);
    });
    var cur = null, wacht = false;
    var actief = function () {
      wacht = false;
      var grens = balk.getBoundingClientRect().bottom + 80, nieuw = null;
      lk.forEach(function (x) { if (x[1].getBoundingClientRect().top <= grens) nieuw = x; });
      if (nieuw === cur) return;
      if (cur) cur[0].removeAttribute("aria-current");
      cur = nieuw;
      if (!cur) return;
      var a = cur[0], ul = a.parentNode.parentNode;
      a.setAttribute("aria-current", "true");
      if (a.offsetLeft < ul.scrollLeft || a.offsetLeft + a.offsetWidth > ul.scrollLeft + ul.clientWidth) {
        ul.scrollTo({ left: Math.max(0, a.offsetLeft - 16), behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
      }
    };
    addEventListener("scroll", function () { if (!wacht) { wacht = true; requestAnimationFrame(actief); } }, { passive: true });
    actief();
  }

  // ---------- 6. allergenen-filter ----------
  var knoppen = doc.querySelectorAll(".filter__knop");
  if (knoppen.length) {
    var stand = doc.querySelector("[data-filter-stand]"), kort = doc.querySelector("[data-filter-kort]");
    var verberg = doc.querySelector("[data-filter-verberg]"), lijst = doc.querySelector(".filter__lijst");
    var prods = doc.querySelectorAll(".prod");
    knoppen.forEach(function (k) {
      k.addEventListener("click", function () {
        k.setAttribute("aria-pressed", k.getAttribute("aria-pressed") === "true" ? "false" : "true");
        filter();
      });
    });
    verberg.addEventListener("click", function () {
      var aan = verberg.getAttribute("aria-pressed") !== "true";
      verberg.setAttribute("aria-pressed", aan ? "true" : "false");
      verberg.textContent = aan ? "Toon alles" : "Verberg wat het bevat";
      lijst.classList.toggle("is-verborgen", aan);
    });
    function filter() {
      var gekozen = [];
      knoppen.forEach(function (k) { if (k.getAttribute("aria-pressed") === "true") gekozen.push(k.getAttribute("data-al")); });
      var nBevat = 0, nOnbekend = 0, nZonder = 0;
      prods.forEach(function (p) {
        var al = p.getAttribute("data-al"), vlag = p.querySelector(".prod__vlag");
        p.classList.remove("is-bevat", "is-onbekend");
        vlag.hidden = true;
        if (!gekozen.length) return;
        if (al === "?") {
          p.classList.add("is-onbekend"); vlag.hidden = false;
          vlag.textContent = "Niet gekend: vraag het ons."; nOnbekend++;
          return;
        }
        var l = al.split(" "), hit = gekozen.filter(function (g) { return l.indexOf(g) > -1; });
        if (hit.length) {
          p.classList.add("is-bevat"); vlag.hidden = false;
          vlag.textContent = "Bevat " + hit.join(", ") + "."; nBevat++;
        } else { nZonder++; }
      });
      stand.hidden = !gekozen.length;
      if (!gekozen.length) { lijst.classList.remove("is-verborgen"); return; }
      lijst.classList.toggle("is-verborgen", verberg.getAttribute("aria-pressed") === "true");
      kort.innerHTML = "<b>Zonder " + gekozen.join(", ") + ": " + nZonder + "</b>. Bevat het: " + nBevat +
        ". Niet gekend: " + nOnbekend + '.<span class="filter__extra"> Bij een ernstige allergie: bel eerst.</span>';
    }
  }

  // ---------- 7. bronnen (review) ----------
  if (/[?&]bronnen=1/.test(location.search)) {
    var BIB = window.BIB || {}, lib = (window.R || "") + "../../research/sectiebibliotheek/img/";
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
