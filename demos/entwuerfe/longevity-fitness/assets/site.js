/* LONGevity Fitness – Entwurf ORDÉ: Menü, „heute geöffnet“, Formular-Attrappe. */
(function () {
  "use strict";
  var doc = document.documentElement;
  doc.classList.add("js");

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

  /* Heute geöffnet? Zeiten aus data-zeiten (Mo..So, Minuten), Zeitzone aus data-zone */
  var uhr = function (min) {
    var h = Math.floor(min / 60), m = min % 60, ap = h < 12 ? "am" : "pm";
    h = h % 12 || 12;
    return h + (m ? ":" + (m < 10 ? "0" : "") + m : "") + " " + ap;
  };
  var TAGE = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"];
  var zeiten = null, teile = {};
  try {
    zeiten = JSON.parse(document.body.getAttribute("data-zeiten"));
    new Intl.DateTimeFormat("en-US", {
      timeZone: document.body.getAttribute("data-zone"), weekday: "short",
      hour: "numeric", minute: "numeric", hourCycle: "h23"
    }).formatToParts(new Date()).forEach(function (t) { teile[t.type] = t.value; });
  } catch (err) { zeiten = null; }
  if (zeiten && teile.weekday) {
    var tag = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"].indexOf(teile.weekday);
    var jetzt = (+teile.hour) * 60 + (+teile.minute);
    var satz;
    var heute = zeiten[tag];
    if (heute[0] !== null && jetzt >= heute[0] && jetzt < heute[1]) {
      satz = "<strong>Open now</strong> until " + uhr(heute[1]) + " today";
    } else {
      for (var i = 0; i < 8; i++) {
        var t = (tag + i) % 7, z = zeiten[t];
        if (z[0] === null) continue;
        if (i === 0 && jetzt >= z[0]) continue;
        satz = "<strong>Closed now</strong> · opens " +
          (i === 0 ? "today" : i === 1 ? "tomorrow" : TAGE[t]) + " at " + uhr(z[0]);
        break;
      }
    }
    document.querySelectorAll("[data-jetzt]").forEach(function (el) { el.innerHTML = satz; });
    document.querySelectorAll(".zeiten").forEach(function (dl) {
      var zeile = dl.children[tag];
      if (zeile) zeile.classList.add("ist-heute");
    });
  }

  /* Formular-Attrappe: nichts wird verschickt */
  document.querySelectorAll("form[data-demo]").forEach(function (f) {
    f.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var h = f.querySelector(".formular-hinweis");
      if (h) h.textContent = "Thanks! In this preview nothing is sent. In the finished site your message goes straight to the studio.";
    });
  });
})();
