/* Bea Sweet Treats – design draft by ORDÉ. No external requests. */
(function () {
  "use strict";
  var ruhig = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Full-page screenshots and the PDF (automated browser): show the phone action bar
     once at the end of the page instead of pinned in the middle of the capture */
  if (navigator.webdriver) document.documentElement.classList.add("aufnahme");

  /* Menu (tablet/phone): aria-expanded, Escape, focus back to the button */
  var knopf = document.querySelector(".menue-knopf");
  var drawer = document.getElementById("drawer");
  if (knopf && drawer) {
    var zu = drawer.querySelector(".zu-knopf");
    var oeffnen = function () {
      drawer.classList.add("offen");
      drawer.removeAttribute("inert");
      drawer.setAttribute("aria-hidden", "false");
      knopf.setAttribute("aria-expanded", "true");
      document.body.classList.add("menue-offen");
      var erster = drawer.querySelector("ul a");
      if (erster) erster.focus();
    };
    var schliessen = function (fokus) {
      drawer.classList.remove("offen");
      drawer.setAttribute("inert", "");
      drawer.setAttribute("aria-hidden", "true");
      knopf.setAttribute("aria-expanded", "false");
      document.body.classList.remove("menue-offen");
      if (fokus) knopf.focus();
    };
    knopf.addEventListener("click", function () {
      if (knopf.getAttribute("aria-expanded") === "true") schliessen(true); else oeffnen();
    });
    if (zu) zu.addEventListener("click", function () { schliessen(true); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && knopf.getAttribute("aria-expanded") === "true") schliessen(true);
      if (e.key === "Tab" && drawer.classList.contains("offen")) {
        var ziele = drawer.querySelectorAll("a, button");
        var a = ziele[0], z = ziele[ziele.length - 1];
        if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); }
        else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); }
      }
    });
    drawer.addEventListener("click", function (e) {
      if (e.target.closest("a")) schliessen(false);
    });
  }

  /* Open / closed today, in Newburgh time (Central Time) */
  var daten = document.getElementById("zeiten-daten");
  if (daten) {
    var zeiten = JSON.parse(daten.textContent);
    var jetzt = new Date();
    var teile = {};
    try {
      new Intl.DateTimeFormat("en-US", { timeZone: "America/Chicago", weekday: "short", hour: "numeric", minute: "numeric", hourCycle: "h23" })
        .formatToParts(jetzt).forEach(function (t) { teile[t.type] = t.value; });
    } catch (e) { teile = null; }
    if (teile) {
      var tage = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
      var tag = tage.indexOf(teile.weekday);
      var minuten = parseInt(teile.hour, 10) * 60 + parseInt(teile.minute, 10);
      var uhr = function (m) {
        var h = Math.floor(m / 60), mm = m % 60, ap = h >= 12 ? "pm" : "am";
        h = h % 12 || 12;
        return h + (mm ? ":" + (mm < 10 ? "0" : "") + mm : "") + " " + ap;
      };
      var naechster = function () {
        for (var i = 1; i <= 7; i++) {
          var t = (tag + i) % 7;
          if (zeiten[t]) return (i === 1 ? "tomorrow" : ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][t]) + " at " + uhr(zeiten[t][0]);
        }
        return "";
      };
      var heute = zeiten[tag];
      var text, offen;
      if (heute && minuten >= heute[0] && minuten < heute[1]) {
        offen = "ja"; text = "Open now until " + uhr(heute[1]);
      } else if (heute && minuten < heute[0]) {
        offen = "nein"; text = "Opens today at " + uhr(heute[0]);
      } else {
        offen = "nein"; text = "Closed now · opens " + naechster();
      }
      document.querySelectorAll("[data-status]").forEach(function (el) {
        el.setAttribute("data-offen", offen);
        var t = el.querySelector(".status-text");
        if (t) t.textContent = text;
      });
      document.querySelectorAll("[data-tag]").forEach(function (el) {
        if (el.getAttribute("data-tag").split(",").indexOf(String(tag)) > -1) el.classList.add("heute");
      });
    }
  }

  /* The one designed moment: the bee's dashed flight path draws itself once */
  var flug = document.querySelector(".flug");
  if (flug && !ruhig && "IntersectionObserver" in window) {
    var pfad = flug.querySelector(".maske-linie");
    if (pfad && pfad.getTotalLength) {
      flug.style.setProperty("--laenge", Math.ceil(pfad.getTotalLength()));
      flug.classList.add("bereit");
      var beob = new IntersectionObserver(function (eintraege) {
        eintraege.forEach(function (e) {
          if (e.isIntersecting) { flug.classList.add("los"); beob.disconnect(); }
        });
      }, { threshold: 0.6 });
      beob.observe(flug);
    }
  }

  /* Preview forms: nothing is sent */
  document.querySelectorAll("form[data-demo]").forEach(function (f) {
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var m = f.querySelector(".meldung");
      if (m) m.textContent = "Thank you! This is a preview, so nothing was sent. On the finished site this goes straight to the bakery's inbox.";
    });
  });
})();
