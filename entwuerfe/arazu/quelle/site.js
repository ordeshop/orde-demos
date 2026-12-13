/* Cafe Arazu — Entwurf ORDÉ. Ohne Bibliotheken, nichts von fremden Servern. */
(function () {
  'use strict';

  /* Screenshots und PDF: Schnellleiste nicht mitten über den Inhalt legen */
  if (navigator.webdriver) document.documentElement.classList.add('standbild');

  /* Menü am Handy: aria-expanded, Escape schließt, Fokus zurück auf den Knopf */
  var kopf = document.querySelector('.kopf');
  var knopf = document.querySelector('.menue-knopf');
  if (kopf && knopf) {
    var setzen = function (offen) {
      kopf.classList.toggle('offen', offen);
      knopf.setAttribute('aria-expanded', offen ? 'true' : 'false');
      knopf.querySelector('.sr').textContent = offen ? 'Close navigation' : 'Open navigation';
    };
    knopf.addEventListener('click', function () {
      setzen(knopf.getAttribute('aria-expanded') !== 'true');
    });
    document.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape' && knopf.getAttribute('aria-expanded') === 'true') {
        setzen(false);
        knopf.focus();
      }
    });
    kopf.querySelectorAll('.navigation a').forEach(function (a) {
      a.addEventListener('click', function () { setzen(false); });
    });
    window.matchMedia('(min-width: 900px)').addEventListener('change', function () { setzen(false); });
  }

  /* Heutige Öffnungszeit (Newburgh liegt in der Zeitzone America/Chicago) */
  var tagHeute = (function () {
    try {
      var kurz = new Intl.DateTimeFormat('en-US', { weekday: 'short', timeZone: 'America/Chicago' }).format(new Date());
      return ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(kurz);
    } catch (e) {
      return new Date().getDay();
    }
  })();
  document.querySelectorAll('[data-heute]').forEach(function (el) {
    var zeiten = JSON.parse(el.getAttribute('data-zeiten'));
    if (zeiten[tagHeute]) el.textContent = 'Open today ' + zeiten[tagHeute];
  });
  document.querySelectorAll('[data-zeitentabelle] tr[data-tag="' + tagHeute + '"]').forEach(function (tr) {
    tr.classList.add('ist-heute');
    var th = tr.querySelector('th');
    var hinweis = document.createElement('span');
    hinweis.className = 'sr';
    hinweis.textContent = ' (today)';
    th.appendChild(hinweis);
  });

  /* Speisekarte: Reiter Lunch / Dinner folgen dem Lesen */
  var reiter = document.querySelectorAll('.reiter a');
  if (reiter.length && 'IntersectionObserver' in window) {
    var aktiv = function (id) {
      reiter.forEach(function (a) {
        var ist = a.getAttribute('href') === '#' + id;
        a.classList.toggle('aktiv', ist);
        if (ist) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current');
      });
    };
    var beobachter = new IntersectionObserver(function (eintraege) {
      eintraege.forEach(function (e) { if (e.isIntersecting) aktiv(e.target.id); });
    }, { rootMargin: '-45% 0px -50% 0px' });
    document.querySelectorAll('.mahlzeit').forEach(function (s) { beobachter.observe(s); });
  }

  /* Formular-Attrappe: nichts wird verschickt */
  document.querySelectorAll('form[data-demo]').forEach(function (form) {
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var status = form.querySelector('.status');
      if (status) status.textContent = 'Thank you. In this preview nothing is sent; on the live site your message goes to Cafe Arazu.';
    });
  });
})();
