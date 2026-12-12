// Jim's Steak House – Entwurf ORDÉ: Menü am Handy, „heute geöffnet“, Formular-Attrappe.
(function () {
  var knopf = document.querySelector('.menue-knopf');
  var nav = document.querySelector('.kopf nav');
  if (knopf && nav) {
    knopf.addEventListener('click', function () {
      var offen = nav.classList.toggle('offen');
      knopf.setAttribute('aria-expanded', offen ? 'true' : 'false');
      knopf.textContent = offen ? 'Close' : 'Menu';
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('offen')) { knopf.click(); knopf.focus(); }
    });
  }

  // Zeiten laut Reservations-Seite (Mo–Sa 16–21 Uhr), Zeitzone Peoria.
  // Widerspricht der Kontakt-Seite; steht deshalb gelb markiert daneben.
  var ZEITEN = { 1: [16, 21], 2: [16, 21], 3: [16, 21], 4: [16, 21], 5: [16, 21], 6: [16, 21] };
  var TAGE = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  function uhr(h) { return (h > 12 ? h - 12 : h) + (h >= 12 ? ' pm' : ' am'); }
  var feld = document.querySelector('[data-status]');
  if (feld) {
    try {
      var teile = new Intl.DateTimeFormat('en-US', { timeZone: 'America/Chicago', weekday: 'short', hour: 'numeric', minute: 'numeric', hour12: false }).formatToParts(new Date());
      var wt = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 };
      var tag, stunde, minute;
      teile.forEach(function (t) {
        if (t.type === 'weekday') tag = wt[t.value];
        if (t.type === 'hour') stunde = parseInt(t.value, 10) % 24;
        if (t.type === 'minute') minute = parseInt(t.value, 10);
      });
      var jetzt = stunde + minute / 60, heute = ZEITEN[tag], text;
      if (heute && jetzt >= heute[0] && jetzt < heute[1]) text = 'Open now, until ' + uhr(heute[1]);
      else if (heute && jetzt < heute[0]) text = 'Open tonight from ' + uhr(heute[0]);
      else {
        var n = 1; while (!ZEITEN[(tag + n) % 7] && n < 7) n++;
        var naechster = (tag + n) % 7;
        text = 'Closed now · opens ' + (n === 1 ? 'tomorrow' : TAGE[naechster]) + ' at ' + uhr(ZEITEN[naechster][0]);
      }
      var s = document.createElement('span');
      s.className = 'live';
      s.textContent = text;
      feld.insertBefore(s, feld.firstChild);
    } catch (e) { /* ohne Intl bleibt nur die Zeile mit den Zeiten */ }
  }

  document.querySelectorAll('form[data-demo]').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var h = f.querySelector('.demo-hinweis');
      if (h) h.textContent = 'Thank you. This is a preview, so nothing was sent. On the live site, Jim\'s would get your request by email.';
    });
  });
})();
