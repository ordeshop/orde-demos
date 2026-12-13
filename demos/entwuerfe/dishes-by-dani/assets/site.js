/* Dishes by Dani – Entwurf ORDÉ: Menü, Wochenplan mit Bestellfrist, Formular-Attrappen. */
(function () {
  "use strict";
  var doc = document.documentElement;
  doc.classList.add("js");
  if (navigator.webdriver) doc.classList.add("im-test");

  /* Handy-Menü */
  var knopf = document.querySelector(".menue-knopf");
  var nav = document.querySelector(".navigation");
  if (knopf && nav) {
    var schliessen = function (fokus) {
      knopf.setAttribute("aria-expanded", "false");
      nav.classList.remove("offen");
      if (fokus) knopf.focus();
    };
    knopf.addEventListener("click", function () {
      var offen = knopf.getAttribute("aria-expanded") === "true";
      knopf.setAttribute("aria-expanded", String(!offen));
      nav.classList.toggle("offen", !offen);
      if (!offen) { var a = nav.querySelector("a"); if (a) a.focus(); }
    });
    document.addEventListener("keydown", function (ev) {
      if (ev.key === "Escape" && knopf.getAttribute("aria-expanded") === "true") schliessen(true);
    });
  }

  /* Wochenplan: heute markieren, nächste Frist ausrechnen (Zeitzone Evansville = America/Chicago) */
  var woche = document.querySelector(".woche");
  if (woche) {
    var KURZ = ["sun", "mon", "tue", "wed", "thu", "fri", "sat"];
    var teile = {};
    try {
      new Intl.DateTimeFormat("en-US", {
        timeZone: "America/Chicago", year: "numeric", month: "numeric", day: "numeric",
        hour: "numeric", minute: "numeric", hourCycle: "h23"
      }).formatToParts(new Date()).forEach(function (t) { teile[t.type] = t.value; });
    } catch (err) { teile = null; }
    if (teile) {
      /* Datum vor Ort als UTC-Datum rechnen, damit Tage sauber addiert werden */
      var heute = new Date(Date.UTC(+teile.year, +teile.month - 1, +teile.day));
      var tag = heute.getUTCDay();
      var minuten = (+teile.hour) * 60 + (+teile.minute);
      var bisDo = (4 - tag + 7) % 7;
      if (bisDo === 0 && minuten >= 22 * 60) bisDo = 7;
      var frist = new Date(heute.getTime() + bisDo * 864e5);
      var abholung = new Date(frist.getTime() + 5 * 864e5);
      var fmt = function (d) {
        return d.toLocaleDateString("en-US", { timeZone: "UTC", weekday: "long", month: "short", day: "numeric" });
      };
      var wann = bisDo === 0 ? "tonight" : bisDo === 1 ? "tomorrow" : "in " + bisDo + " days";
      var satz = woche.querySelector("[data-frist]");
      if (satz) {
        satz.innerHTML = "Next order deadline: <strong>" + fmt(frist) + ", 10 pm</strong> (" + wann +
          "). Meals are ready " + fmt(abholung) + ".";
      }
      var zelle = woche.querySelector('[data-tag="' + KURZ[tag] + '"]');
      if (zelle) zelle.classList.add("ist-heute");
    }

    /* Linie von der Frist bis zur Abholung: Länge messen, einmal wachsen lassen */
    var linie = woche.querySelector(".woche-linie");
    var band = woche.querySelector(".woche-band");
    var di = woche.querySelector('[data-tag="tue"]');
    var messen = function () {
      if (!linie || !band || !di) return;
      var b = band.getBoundingClientRect(), d = di.getBoundingClientRect();
      var senkrecht = window.matchMedia("(max-width: 860px)").matches;
      if (senkrecht) { linie.style.height = Math.round(d.top - b.top + 16) + "px"; linie.style.width = ""; }
      else { linie.style.width = Math.round(d.left - b.left + 28) + "px"; linie.style.height = ""; }
    };
    messen();
    window.addEventListener("resize", messen);
    if ("IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (eintraege) {
        eintraege.forEach(function (x) {
          if (x.isIntersecting) { woche.classList.add("an"); io.disconnect(); }
        });
      }, { threshold: 0.35 });
      io.observe(woche);
    } else {
      woche.classList.add("an");
    }
  }

  /* Formular-Attrappen: prüfen, nichts verschicken */
  Array.prototype.forEach.call(document.querySelectorAll("form[data-demo]"), function (form) {
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var meldung = form.querySelector(".formular-meldung");
      var fehlt = [];
      Array.prototype.forEach.call(form.querySelectorAll("[required]"), function (f) {
        var leer = f.type === "checkbox" ? !f.checked : !f.value.trim();
        f.setAttribute("aria-invalid", leer ? "true" : "false");
        if (leer) {
          var l = form.querySelector('label[for="' + f.id + '"]');
          fehlt.push(l ? l.textContent.replace("*", "").trim() : f.name);
        }
      });
      if (!meldung) return;
      meldung.hidden = false;
      meldung.textContent = fehlt.length
        ? "Please fill in: " + fehlt.join(", ") + "."
        : "Thanks! This is a preview, so nothing was sent. On the live site Dani gets your request by email.";
    });
  });
})();
