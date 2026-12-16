/* Frituur De Ketel · minimale JS
   1. 'Nu open'-status in Belgische tijd (Europe/Brussels), uit één urenlijst.
      Test: voeg ?nu=2026-12-18T20:45 toe aan de URL (Belgische kloktijd).
   2. Rubrieken van de kaart (gsm: paneel vanuit de tray, desktop: actieve rubriek).
   3. 'Toon bronnen': toont per sectie het bibliotheek-ID, de naam en een miniatuur. */
(function () {
  "use strict";

  // ---------- 1. uren ----------
  // dag (0 = zondag) -> [open, dicht] in minuten. Definitief, bevestigd 16-12-2026.
  var UREN = { 1: [720, 1260], 2: [720, 1260], 3: [720, 1260], 4: [720, 1260], 5: [780, 1260] };
  var DAGNAAM = ["zondag", "maandag", "dinsdag", "woensdag", "donderdag", "vrijdag", "zaterdag"];

  function hhmm(min) {
    var h = Math.floor(min / 60), m = min % 60;
    return (h < 10 ? "0" : "") + h + ":" + (m < 10 ? "0" : "") + m;
  }

  function nuInBrussel() {
    var q = /[?&]nu=(\d{4})-(\d\d)-(\d\d)T(\d\d):(\d\d)/.exec(location.search);
    if (q) {
      var d = new Date(Date.UTC(+q[1], +q[2] - 1, +q[3]));
      return { dag: d.getUTCDay(), min: +q[4] * 60 + +q[5] };
    }
    var delen = {};
    new Intl.DateTimeFormat("en-GB", {
      timeZone: "Europe/Brussels", weekday: "short", hour: "2-digit", minute: "2-digit", hourCycle: "h23"
    }).formatToParts(new Date()).forEach(function (p) { delen[p.type] = p.value; });
    var wd = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 }[delen.weekday];
    return { dag: wd, min: +delen.hour * 60 + +delen.minute };
  }

  function status() {
    var nu = nuInBrussel(), u = UREN[nu.dag];
    if (u && nu.min >= u[0] && nu.min < u[1]) {
      var rest = u[1] - nu.min;
      var h = Math.floor(rest / 60), m = rest % 60;
      return {
        open: true, dag: nu.dag,
        kort: rest <= 30 ? "Nog open tot " + hhmm(u[1]) + " (nog " + rest + " min)" : "Nu open tot " + hhmm(u[1]),
        aftel: "sluit over " + (h ? h + " u " : "") + m + " min"
      };
    }
    if (u && nu.min < u[0]) {
      return { open: false, dag: nu.dag, kort: "Gesloten, vandaag open vanaf " + hhmm(u[0]),
               aftel: "De ketel warmt op. Vooruit bestellen kan al." };
    }
    for (var i = 1; i <= 7; i++) {
      var d = (nu.dag + i) % 7;
      if (UREN[d]) {
        var wanneer = i === 1 ? "morgen" : DAGNAAM[d];
        return { open: false, dag: nu.dag, kort: "Gesloten, " + wanneer + " open vanaf " + hhmm(UREN[d][0]),
                 aftel: "De ketel staat koud. Vooruit bestellen kan al." };
      }
    }
  }

  function toonStatus() {
    var s = status();
    if (!s) return;
    document.querySelectorAll('[data-status="kort"]').forEach(function (el) { el.textContent = s.kort; });
    document.querySelectorAll('[data-status="aftel"]').forEach(function (el) { el.textContent = s.aftel; });
    document.querySelectorAll("[data-status-dot]").forEach(function (el) {
      el.classList.toggle("is-open", s.open);
      el.classList.toggle("is-dicht", !s.open);
    });
    document.querySelectorAll("tr[data-dag]").forEach(function (tr) {
      var is = +tr.getAttribute("data-dag") === s.dag;
      tr.classList.toggle("is-vandaag", is);
      var th = tr.querySelector("th"), lab = th.querySelector(".vandaag");
      if (is && !lab) {
        lab = document.createElement("span");
        lab.className = "vandaag";
        lab.textContent = " (vandaag)";
        th.appendChild(lab);
      } else if (!is && lab) { lab.remove(); }
    });
  }
  toonStatus();
  setInterval(toonStatus, 30000);

  // ---------- 2. rubrieken ----------
  var paneel = document.getElementById("rubrieken");
  if (paneel) {
    var knop = document.querySelector("[data-rubrieken]");
    var sluit = paneel.querySelector("[data-rubrieken-sluit]");
    var mobiel = window.matchMedia("(max-width: 959px)");
    if (knop) {
      knop.setAttribute("role", "button");
      knop.setAttribute("aria-expanded", "false");
    }
    function zet(open) {
      paneel.classList.toggle("is-open", open);
      if (knop) knop.setAttribute("aria-expanded", String(open));
      if (open) { var a = paneel.querySelector("a"); if (a) a.focus(); }
    }
    if (knop) knop.addEventListener("click", function (ev) {
      if (!mobiel.matches) return;
      ev.preventDefault();
      zet(!paneel.classList.contains("is-open"));
    });
    if (sluit) sluit.addEventListener("click", function () { zet(false); if (knop) knop.focus(); });
    paneel.addEventListener("click", function (ev) { if (ev.target.closest("a")) zet(false); });
    document.addEventListener("keydown", function (ev) {
      if (ev.key === "Escape" && paneel.classList.contains("is-open")) { zet(false); if (knop) knop.focus(); }
    });

    var links = {};
    paneel.querySelectorAll("a").forEach(function (a) { links[a.getAttribute("href").slice(1)] = a; });
    if ("IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (items) {
        items.forEach(function (it) {
          if (it.isIntersecting && links[it.target.id]) {
            Object.keys(links).forEach(function (k) { links[k].removeAttribute("aria-current"); });
            links[it.target.id].setAttribute("aria-current", "true");
          }
        });
      }, { rootMargin: "-20% 0px -70% 0px" });
      Object.keys(links).forEach(function (id) { var s = document.getElementById(id); if (s) io.observe(s); });
    }
  }

  // ---------- 3. bronnen ----------
  var lib = document.documentElement.getAttribute("data-lib") || "";
  var BIB = window.BIB || {};
  function badges() {
    document.querySelectorAll("[data-section]").forEach(function (sec) {
      if (sec.querySelector(":scope > .bron")) return;
      var ids = [sec.getAttribute("data-section")].concat((sec.getAttribute("data-section-extra") || "").split(" ").filter(Boolean));
      var box = document.createElement("div");
      box.className = "bron";
      box.setAttribute("aria-hidden", "true");
      var html = "";
      ids.forEach(function (id, i) {
        var b = BIB[id] || { naam: "?", img: null };
        if (i === 0 && b.img) html += '<img src="' + lib + b.img + '" alt="">';
        html += "<b>" + id + (i ? " (detail)" : "") + "</b>" + b.naam;
        if (i < ids.length - 1) html += "<br>";
      });
      box.innerHTML = html;
      sec.prepend(box);
    });
  }
  function bronnen(aan) {
    document.documentElement.classList.toggle("toon-bronnen", aan);
    document.querySelectorAll("[data-bronnen-toggle]").forEach(function (b) {
      b.setAttribute("aria-pressed", String(aan));
      if (b.classList.contains("bronknop")) b.textContent = aan ? "Verberg bronnen" : "Toon bronnen";
    });
    if (aan) badges();
    else document.querySelectorAll(".bron").forEach(function (b) { b.remove(); });
    try { localStorage.setItem("ketel-bronnen", aan ? "1" : "0"); } catch (e) {}
  }
  document.querySelectorAll("[data-bronnen-toggle]").forEach(function (b) {
    b.addEventListener("click", function () {
      bronnen(!document.documentElement.classList.contains("toon-bronnen"));
    });
  });
  var bewaard = null;
  try { bewaard = localStorage.getItem("ketel-bronnen"); } catch (e) {}
  if (bewaard === "1" || /[?&]bronnen=1/.test(location.search)) bronnen(true);
})();
