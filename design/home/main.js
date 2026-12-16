/* Frituur De Ketel · homepage-ontwerp
   1. Status "nu open" in Belgische tijd (Europe/Brussels), uit één bron.
   2. Schakelaar "Toon bronnen": toont per sectie de referentiesite. */

(function () {
  "use strict";

  /* ---------- 1. Openingsuren: één bron ---------- */
  // 0 = zondag … 6 = zaterdag. [open, dicht] in minuten na middernacht.
  var UREN = {
    0: null,
    1: [720, 1260],
    2: [720, 1260],
    3: [720, 1260],
    4: [720, 1260],
    5: [780, 1260],
    6: null
  };
  var DAGNAMEN = ["zondag", "maandag", "dinsdag", "woensdag", "donderdag", "vrijdag", "zaterdag"];

  function hhmm(min) {
    var h = Math.floor(min / 60), m = min % 60;
    return (h < 10 ? "0" : "") + h + ":" + (m < 10 ? "0" : "") + m;
  }

  function nuInBrussel() {
    var delen = new Intl.DateTimeFormat("en-GB", {
      timeZone: "Europe/Brussels", weekday: "short", hour: "2-digit", minute: "2-digit", hourCycle: "h23"
    }).formatToParts(new Date());
    var d = {};
    delen.forEach(function (p) { d[p.type] = p.value; });
    var dag = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"].indexOf(d.weekday);
    return { dag: dag, min: parseInt(d.hour, 10) * 60 + parseInt(d.minute, 10) };
  }

  function volgendeOpening(dag, min) {
    for (var i = 0; i < 8; i++) {
      var d = (dag + i) % 7, u = UREN[d];
      if (u && (i > 0 || min < u[0])) {
        var wanneer = i === 0 ? "vandaag" : i === 1 ? "morgen" : DAGNAMEN[d];
        return { wanneer: wanneer, uur: hhmm(u[0]) };
      }
    }
    return null;
  }

  function status() {
    var nu = nuInBrussel(), u = UREN[nu.dag];
    if (u && nu.min >= u[0] && nu.min < u[1]) {
      var rest = u[1] - nu.min;
      return {
        open: true,
        kort: "Nu open, tot " + hhmm(u[1]),
        lang: rest <= 30 ? "Nog open tot " + hhmm(u[1]) + " (nog " + rest + " min)" : "Open tot " + hhmm(u[1]),
        bestel: "Afhalen in de zaak. Je bestelt op onze bestelpagina (Unipage).",
        dag: nu.dag
      };
    }
    var v = volgendeOpening(nu.dag, nu.min);
    var opent = v ? "opent " + v.wanneer + " om " + v.uur : "";
    return {
      open: false,
      kort: "Gesloten, " + opent,
      lang: u && nu.min < u[0] ? "Open van " + hhmm(u[0]) + " tot " + hhmm(u[1]) : "Gesloten, " + opent,
      bestel: "Nu gesloten. We " + opent + ".",
      dag: nu.dag
    };
  }

  function toonStatus() {
    var s = status();
    document.querySelectorAll("[data-status-short]").forEach(function (el) {
      el.textContent = s.kort;
      el.setAttribute("data-open", s.open ? "ja" : "nee");
    });
    document.querySelectorAll("[data-status-long]").forEach(function (el) {
      el.textContent = s.lang;
      el.hidden = false;
    });
    document.querySelectorAll("[data-status-label]").forEach(function (el) { el.hidden = false; });
    document.querySelectorAll("[data-order-note]").forEach(function (el) { el.textContent = s.bestel; });
    document.querySelectorAll(".uren__rij").forEach(function (rij) {
      var dagen = rij.getAttribute("data-days").split(",").map(Number);
      var isVandaag = dagen.indexOf(s.dag) !== -1;
      rij.toggleAttribute("data-vandaag", isVandaag);
      rij.querySelector(".uren__vandaag").hidden = !isVandaag;
    });
  }

  toonStatus();
  setInterval(toonStatus, 60000);

  /* ---------- 2. Bronnen ---------- */
  var B = "bronnen/";
  var BRONNEN = {
    kop: {
      kant: "rechts",
      titel: "Kop · The One. Burger Bcn",
      award: "Awwwards Honorable Mention, 04-03-2024",
      url: "https://www.theoneburgerbcn.com/",
      leen: "Balk van blokken met harde lijnen; bestellen als eerste blok, het merk als gekleurd blok rechts; op gsm geen hamburger.",
      crops: ["header-theone-d.jpg", "header-theone-m.jpg"]
    },
    hero: {
      kant: "rechts",
      titel: "Hero · TÒPAS + The One. Burger Bcn",
      award: "TÒPAS: Awwwards HM 27-10-2026 · The One: Awwwards HM 04-03-2024",
      url: "https://bar-topas.ch/",
      url2: "https://www.theoneburgerbcn.com/",
      leen: "TÒPAS: reuzenwoordmerk, eten in het midden, tekst linksonder, uren van vandaag rechtsonder in geel. The One: actiebalk in cellen onderaan de hero.",
      crops: ["hero-topas-d.jpg", "hero-topas-m.jpg", "hero-theone-d.jpg"]
    },
    troeven: {
      kant: "links",
      titel: "Troeven · Pizza Amici",
      award: "Awwwards Honorable Mention, 05-07-2026",
      url: "https://www.pizza-amici.nl/",
      leen: "Schuine banden over de volle breedte, elk één hard feit in smalle kapitalen, afwisselende kleuren met dubbele randlijn.",
      crops: ["usp-amici-strips-d.jpg", "usp-amici-strips-m.jpg"]
    },
    kaart: {
      kant: "rechts",
      titel: "Naar de kaart · Stack Shack",
      award: "Awwwards Honorable Mention, 14-08-2023",
      url: "https://stackshack.co.uk/",
      leen: "Gesplitst blok: geel vlak met reuzentitel, één zin en één knop; rechts één productfoto. Op gsm het vlak boven de foto.",
      crops: ["kaart-stackshack-split-d.jpg", "kaart-stackshack-split-m.jpg"]
    },
    praktisch: {
      kant: "rechts",
      titel: "Praktisch · TÒPAS + Tacos Aquí",
      award: "TÒPAS: Awwwards HM 27-10-2026 · Tacos Aquí: Awwwards-nominee",
      url: "https://bar-topas.ch/",
      url2: "https://tacosaquibali.com/",
      leen: "TÒPAS: 'Horaires' met reuzencijfers en een sticker op de rij van vandaag; adres groot met Route- en telefoonknop. Tacos Aquí: de gevel als zwart-witfoto.",
      crops: ["uren-topas-horaires-d.jpg", "locatie-topas-adres-d.jpg", "locatie-tacos-kaarten-d.jpg"]
    },
    voet: {
      kant: "links",
      titel: "Footer · TÒPAS",
      award: "Awwwards Honorable Mention, 27-10-2026",
      url: "https://bar-topas.ch/",
      leen: "Eén uitroep over de volle breedte ('¡VAAAMOS!') met een kleine grappige 'vertaling' erboven, daaronder een smalle rij met logo en links.",
      crops: ["footer-topas-vaaamos-d.jpg", "footer-topas-vaaamos-m.jpg"]
    },
    onderbalk: {
      kant: "links",
      titel: "Onderbalk gsm · Bavet",
      award: "geen erkenning gevonden (Belgische referentie)",
      url: "https://bavet.eu/",
      leen: "Vaste knoppenbalk onderaan binnen bereik van de duim. Bavet heeft er drie (menu, tafel, bestellen); wij twee: Bestellen en Bellen.",
      crops: ["onderbalk-bavet-m.jpg", "onderbalk-bavet-d.jpg"]
    }
  };

  function host(u) { return u.replace(/^https?:\/\/(www\.)?/, "").replace(/\/$/, ""); }

  function maakLabel(b) {
    var a = document.createElement("aside");
    a.className = "bron";
    a.setAttribute("aria-label", "Bron van deze sectie");
    if (b.kant === "rechts") { a.style.left = "auto"; a.style.right = "10px"; }
    var links = '<a href="' + b.url + '" target="_blank" rel="noopener">' + host(b.url) + "</a>";
    if (b.url2) links += ' · <a href="' + b.url2 + '" target="_blank" rel="noopener">' + host(b.url2) + "</a>";
    var duimen = b.crops.map(function (c) {
      return '<a href="' + B + c + '" target="_blank" rel="noopener"><img src="' + B + c + '" alt="Referentie: ' + c + '" loading="lazy"></a>';
    }).join("");
    a.innerHTML = "<strong>" + b.titel + "</strong>" + b.award + "<br>" + links +
      "<br><em>Geleend:</em> " + b.leen + '<div class="bron__duimen">' + duimen + "</div>";
    return a;
  }

  var knop = document.querySelector("[data-bron-toggle]");
  var gemaakt = false;
  function zet(aan) {
    if (aan && !gemaakt) {
      document.querySelectorAll("[data-src]").forEach(function (s) {
        var b = BRONNEN[s.getAttribute("data-src")];
        if (b) s.appendChild(maakLabel(b));
      });
      gemaakt = true;
    }
    document.body.classList.toggle("bronnen-aan", aan);
    knop.setAttribute("aria-pressed", aan ? "true" : "false");
    knop.textContent = aan ? "Verberg bronnen" : "Toon bronnen";
  }
  knop.addEventListener("click", function () { zet(!document.body.classList.contains("bronnen-aan")); });
  if (/[?&]bronnen=1/.test(location.search)) zet(true);
})();
