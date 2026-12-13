/* Ms. Gilmore's – Entwurf von ORDÉ. Menü, Live-Öffnungszeiten (Zeitzone Springfield, MO), Formular-Attrappen. */
(function () {
  "use strict";

  /* Menü am Handy */
  var knopf = document.querySelector(".menue-knopf");
  var navi = document.getElementById("navi");
  var schleier = null;
  function zu() {
    navi.classList.remove("offen");
    knopf.setAttribute("aria-expanded", "false");
    knopf.textContent = "Menu";
    if (schleier) { schleier.remove(); schleier = null; }
  }
  if (knopf && navi) {
    knopf.addEventListener("click", function () {
      if (navi.classList.contains("offen")) { zu(); knopf.focus(); return; }
      navi.classList.add("offen");
      knopf.setAttribute("aria-expanded", "true");
      knopf.textContent = "Close";
      schleier = document.createElement("div");
      schleier.className = "schleier";
      schleier.addEventListener("click", zu);
      document.body.appendChild(schleier);
      var erster = navi.querySelector("a");
      if (erster) erster.focus();
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && navi.classList.contains("offen")) { zu(); knopf.focus(); }
    });
  }

  /* Live-Öffnungszeiten */
  var daten = document.getElementById("zeiten-daten");
  if (daten) {
    var z = JSON.parse(daten.textContent);
    var tage = ["sun", "mon", "tue", "wed", "thu", "fri", "sat"];
    var namen = { sun: "Sunday", mon: "Monday", tue: "Tuesday", wed: "Wednesday", thu: "Thursday", fri: "Friday", sat: "Saturday" };
    var jetzt;
    try {
      var teile = new Intl.DateTimeFormat("en-US", { timeZone: z.zeitzone, weekday: "short", hour: "numeric", minute: "numeric", hourCycle: "h23" })
        .formatToParts(new Date());
      var t = {}; teile.forEach(function (p) { t[p.type] = p.value; });
      jetzt = { tag: t.weekday.toLowerCase().slice(0, 3), min: parseInt(t.hour, 10) % 24 * 60 + parseInt(t.minute, 10) };
    } catch (e) { jetzt = null; }

    function minuten(s) { var a = s.split(":"); return +a[0] * 60 + +a[1]; }
    function uhr(s) {
      var m = minuten(s), h = Math.floor(m / 60), mm = m % 60, ap = h >= 12 ? "pm" : "am";
      h = h % 12 || 12;
      return h + (mm ? ":" + (mm < 10 ? "0" : "") + mm : "") + " " + ap;
    }
    function status(bereich) {
      var woche = z.bereiche[bereich];
      var heute = woche[jetzt.tag];
      if (heute && jetzt.min >= minuten(heute[0]) && jetzt.min < minuten(heute[1])) {
        return { offen: true, text: "Open now · until " + uhr(heute[1]) };
      }
      if (heute && jetzt.min < minuten(heute[0])) {
        return { offen: false, text: "Opens today at " + uhr(heute[0]) };
      }
      var i = tage.indexOf(jetzt.tag);
      for (var n = 1; n <= 7; n++) {
        var tag = tage[(i + n) % 7];
        if (woche[tag]) {
          return { offen: false, text: "Closed now · opens " + (n === 1 ? "tomorrow" : namen[tag]) + " at " + uhr(woche[tag][0]) };
        }
      }
      return { offen: false, text: "" };
    }
    if (jetzt) {
      document.querySelectorAll("[data-status]").forEach(function (el) {
        var s = status(el.getAttribute("data-status"));
        el.textContent = s.text;
        el.setAttribute("data-offen", s.offen ? "1" : "0");
        el.hidden = !s.text;
      });
      document.querySelectorAll("tr[data-tag]").forEach(function (tr) {
        if (tr.getAttribute("data-tag").split(" ").indexOf(jetzt.tag) > -1) tr.classList.add("ist-heute");
      });
    }
  }

  /* Formulare: Attrappen, es wird nichts verschickt */
  document.querySelectorAll("form[data-demo]").forEach(function (f) {
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var m = f.querySelector(".meldung");
      if (m) m.textContent = "This is a preview: nothing was sent. On the finished site, your message goes straight to Gilmore's.";
    });
  });
})();
