// -*- coding: utf-8 -*-
/*
Erzeugt die Scroll-Videos der Showreels fuer byorde.com.

Fuer jedes Showreel entsteht ein kurzes Video, in dem jemand durch die Seite
scrollt und die Maus bewegt:
  vorschau/<name>.mp4       deutsche Seite (index.html)
  vorschau/<name>-en.mp4    englische Seite (en.html), wenn es sie gibt

Die Website zeigt sie in den Showreel-Karten anstelle des Standbilds und
spielt sie ab, sobald die Karte sichtbar ist (quelle/script.js in orde-website).
Aendert sich ein Showreel, muss dieses Skript fuer es einmal laufen.

Aufruf (Node, Playwright global installiert, ffmpeg im Pfad):
    NODE_PATH="$(npm root -g)" node aufnahme-erzeugen.js             alle Showreels
    NODE_PATH="$(npm root -g)" node aufnahme-erzeugen.js sog forma   nur diese

Wie es funktioniert: Ein Bild aufzunehmen dauert rund 0,1 Sekunden, viel
laenger als ein echtes Bild. Damit die Seite trotzdem in Echtzeit wirkt,
bekommt sie eine eigene Uhr (performance.now, Date.now, requestAnimationFrame,
setTimeout/setInterval, CSS-Animationen und die Filme in der Seite). Die Uhr
laeuft nur weiter, wenn das Skript sie einen Schritt weiterdreht. So entsteht
jedes Bild genau zu seiner Zeit, ohne Ruckler und ohne Zeitraffer.

Mit Google Chrome aufnehmen (Chromium kann kein MP4), mit Grafikkarte (Metal).
*/
const { chromium } = require('playwright');
const http = require('http');
const fs = require('fs');
const path = require('path');
const os = require('os');
const { execFileSync } = require('child_process');

const WURZEL = __dirname;
const DEMOS = path.join(WURZEL, 'demos');
const ZIEL = path.join(WURZEL, 'vorschau');
const CHROME = process.env.PLAYWRIGHT_CHROMIUM || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';

const BREITE = 1100, HOEHE = 705;     // wie die Vorschaubilder
const AUS_BREITE = 880;               // Videobreite (Karten sind rund 520 px breit, am Retina-Schirm doppelt)
const FPS = 30;                       // Bilder pro Sekunde im Video
const TAKT = 2;                       // Uhrschritte je Videobild (Seite laeuft mit 60 Bildern/s)
const VORLAUF = 7;                    // Sekunden Vorspann, die nicht ins Video kommen
const DAUER = Number(process.env.DAUER) || 16;   // Sekunden Video
const AUSLASSEN = ['monolith'];       // Showreels, die nicht auf byorde.com stehen
const CRF = 30;                       // H.264-Qualitaet. Kleiner = schoener und groesser.

// Scroll-Ablauf wie ein Mensch: kurz stehen, dann Schwung fuer Schwung
// (je knapp eine Bildschirmhoehe), dazwischen kurze Pausen.
const START_PAUSE = 1.0, SCHWUNG = 1.25, PAUSE = 0.45, WEITE = 0.95;

function weich(x) { return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; }

function scrollBei(t, max) {
  if (t <= START_PAUSE) return 0;
  const u = t - START_PAUSE, takt = SCHWUNG + PAUSE;
  const n = Math.floor(u / takt), rest = u - n * takt;
  const anteil = n + (rest < SCHWUNG ? weich(rest / SCHWUNG) : 1);
  return Math.min(max, anteil * WEITE * HOEHE);
}

function mausBei(t) {
  return {
    x: BREITE / 2 + BREITE * 0.28 * Math.sin(2 * Math.PI * t / 7),
    y: HOEHE / 2 + HOEHE * 0.22 * Math.sin(2 * Math.PI * t / 5 + 1),
  };
}

// Laeuft in der Seite vor jedem anderen Skript: die eigene Uhr.
function uhrEinbauen() {
  // Seiten wie forma rechnen bei navigator.webdriver absichtlich einfacher (fuer die
  // Software-Grafik der Vorschaubilder). Hier laeuft echte Grafik: volle Qualitaet.
  try { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); } catch (e) {}
  const R = {
    now: performance.now.bind(performance), dnow: Date.now,
    raf: window.requestAnimationFrame.bind(window), caf: window.cancelAnimationFrame.bind(window),
    st: window.setTimeout.bind(window), ct: window.clearTimeout.bind(window),
    si: window.setInterval.bind(window), ci: window.clearInterval.bind(window),
    pause: HTMLMediaElement.prototype.pause,
  };
  const u = window.__uhr = {
    t: 0, basis: R.now(), dbasis: R.dnow(), q: new Map(), timer: new Map(), id: 1,
    anim: new WeakMap(), film: new WeakMap(), gehalten: new Set(),
  };
  performance.now = () => u.basis + u.t;
  Date.now = () => Math.round(u.dbasis + u.t);
  window.requestAnimationFrame = cb => { const id = u.id++; u.q.set(id, cb); return id; };
  window.cancelAnimationFrame = id => { u.q.delete(id); };
  const neuerTimer = (fn, ms, args, wdh) => {
    const id = u.id++; ms = Math.max(0, Number(ms) || 0);
    u.timer.set(id, { due: u.t + ms, ms, fn, args, wdh }); return id;
  };
  window.setTimeout = (fn, ms, ...a) => neuerTimer(fn, ms, a, false);
  window.setInterval = (fn, ms, ...a) => neuerTimer(fn, ms, a, true);
  window.clearTimeout = window.clearInterval = id => { u.timer.delete(id); };
  // Pausiert die Seite selbst einen Film, laeuft er auch fuer die Uhr nicht weiter.
  HTMLMediaElement.prototype.pause = function () { u.gehalten.delete(this); return R.pause.call(this); };

  u.schritt = async (dt, warten) => {
    u.t += dt;
    const ts = u.basis + u.t;
    // Timer, die jetzt dran sind
    for (let runde = 0; runde < 50; runde++) {
      const faellig = [...u.timer.entries()].filter(([, x]) => x.due <= u.t).sort((a, b) => a[1].due - b[1].due);
      if (!faellig.length) break;
      for (const [id, x] of faellig) {
        if (!u.timer.has(id)) continue;
        if (x.wdh) x.due += Math.max(x.ms, 4); else u.timer.delete(id);
        try { typeof x.fn === 'function' ? x.fn(...x.args) : (0, eval)(x.fn); } catch (e) { console.error(e); }
      }
    }
    // CSS- und Web-Animationen auf die Uhr setzen
    for (const a of document.getAnimations()) {
      let r = u.anim.get(a);
      if (!r) { r = { s: u.t - dt, c: Number(a.currentTime) || 0 }; u.anim.set(a, r); }
      try { a.pause(); a.currentTime = r.c + (u.t - r.s); } catch (e) {}
    }
    // Filme: laufende anhalten und auf ihre Uhrzeit spulen
    const filme = [...document.querySelectorAll('video'), ...u.gehalten];
    const spulen = [];
    for (const v of new Set(filme)) {
      if (!v.paused) { u.gehalten.add(v); R.pause.call(v); }
      if (!u.gehalten.has(v) || !(v.duration > 0) || !isFinite(v.duration)) continue;
      let r = u.film.get(v);
      if (!r) { r = { s: u.t - dt, c: v.currentTime }; u.film.set(v, r); }
      let z = r.c + (u.t - r.s) / 1000 * (v.playbackRate || 1);
      z = v.loop ? z % v.duration : Math.min(z, v.duration - 0.02);
      if (!warten) { v.currentTime = z; continue; }
      spulen.push(new Promise(ok => {
        const fertig = () => ok(); v.addEventListener('seeked', fertig, { once: true });
        v.currentTime = z; R.st(fertig, 700);
      }));
    }
    await Promise.all(spulen);
    // Ein echter Bildtakt, damit Scroll-Ereignisse ankommen
    await new Promise(ok => R.raf(ok));
    const q = u.q; u.q = new Map();
    for (const cb of q.values()) { try { cb(ts); } catch (e) { console.error(e); } }
    await new Promise(ok => R.raf(() => R.raf(ok)));
  };
}

function showreelsFinden(auswahl) {
  const namen = fs.readdirSync(DEMOS).filter(n => {
    const f = path.join(DEMOS, n, 'index.html');
    return fs.existsSync(f) && fs.readFileSync(f, 'utf8').slice(0, 600).includes('data-showreel');
  }).filter(n => !AUSLASSEN.includes(n)).sort();
  if (!auswahl.length) return namen;
  const fremd = auswahl.filter(a => !namen.includes(a));
  if (fremd.length) { console.log('Kein Showreel: ' + fremd.join(', ') + '\nVorhanden: ' + namen.join(', ')); process.exit(1); }
  return auswahl;
}

function serverStarten() {
  const typ = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css',
    '.mp4': 'video/mp4', '.webm': 'video/webm', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.png': 'image/png',
    '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.json': 'application/json', '.glb': 'model/gltf-binary' };
  const server = http.createServer((req, res) => {
    const datei = path.join(WURZEL, decodeURIComponent(req.url.split('?')[0]));
    if (!datei.startsWith(WURZEL)) { res.writeHead(403); return res.end(); }
    fs.stat(datei, (fehler, info) => {
      if (fehler || !info.isFile()) { res.writeHead(404); return res.end(); }
      const art = typ[path.extname(datei)] || 'application/octet-stream';
      const bereich = req.headers.range && /bytes=(\d*)-(\d*)/.exec(req.headers.range);
      if (bereich) {   // Filme wollen Teilstuecke, sonst kann der Browser nicht spulen
        const von = bereich[1] ? +bereich[1] : 0, bis = bereich[2] ? +bereich[2] : info.size - 1;
        res.writeHead(206, { 'content-type': art, 'accept-ranges': 'bytes', 'content-length': bis - von + 1,
          'content-range': `bytes ${von}-${bis}/${info.size}` });
        return fs.createReadStream(datei, { start: von, end: bis }).pipe(res);
      }
      res.writeHead(200, { 'content-type': art, 'accept-ranges': 'bytes', 'content-length': info.size });
      fs.createReadStream(datei).pipe(res);
    });
  });
  return new Promise(ok => server.listen(0, '127.0.0.1', () => ok(server)));
}

async function aufnehmen(browser, url, ziel) {
  const ordner = fs.mkdtempSync(path.join(os.tmpdir(), 'orde-aufnahme-'));
  const seite = await browser.newPage({ viewport: { width: BREITE, height: HOEHE }, deviceScaleFactor: 1 });
  await seite.addInitScript(uhrEinbauen);
  await seite.goto(url, { waitUntil: 'load' });
  // Die fps-Anzeige zeigt nur die Bildrate der Aufnahme, nicht die eines echten Geraets
  await seite.addStyleTag({ content: '.hud-fps,.hud-rechts>span[aria-hidden]{visibility:hidden!important}' });
  const max = await seite.evaluate(() => document.documentElement.scrollHeight - innerHeight);
  const dt = 1000 / (FPS * TAKT);
  const start = mausBei(0);
  await seite.mouse.move(start.x, start.y);
  // Vorspann durchlaufen lassen, ohne aufzunehmen
  for (let i = 0; i < VORLAUF * FPS * TAKT; i++) await seite.evaluate(d => window.__uhr.schritt(d, false), dt);
  const bilder = DAUER * FPS;
  for (let b = 0; b < bilder; b++) {
    for (let k = 0; k < TAKT; k++) {
      const t = (b * TAKT + k + 1) / (FPS * TAKT);
      const m = mausBei(t);
      await seite.mouse.move(m.x, m.y);
      await seite.evaluate(([y, d, w]) => { window.scrollTo(0, y); return window.__uhr.schritt(d, w); },
        [Math.round(scrollBei(t, max)), dt, k === TAKT - 1]);
    }
    await seite.screenshot({ path: path.join(ordner, String(b).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 94 });
  }
  await seite.close();
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(ordner, '%05d.jpg'),
    '-vf', `scale=${AUS_BREITE}:-2:flags=lanczos`, '-c:v', 'libx264', '-preset', 'slow', '-crf', String(CRF),
    '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-movflags', '+faststart', '-an', ziel]);
  fs.rmSync(ordner, { recursive: true, force: true });
  console.log(`  ${path.relative(WURZEL, ziel).padEnd(26)} ${(fs.statSync(ziel).size / 1024).toFixed(0).padStart(6)} KB`);
}

(async () => {
  const namen = showreelsFinden(process.argv.slice(2));
  fs.mkdirSync(ZIEL, { recursive: true });
  const server = await serverStarten();
  const basis = `http://127.0.0.1:${server.address().port}/demos/`;
  const browser = await chromium.launch({ executablePath: CHROME,
    args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required', '--mute-audio'] });
  for (const name of namen) {
    await aufnehmen(browser, basis + name + '/index.html', path.join(ZIEL, name + '.mp4'));
    if (fs.existsSync(path.join(DEMOS, name, 'en.html')))
      await aufnehmen(browser, basis + name + '/en.html', path.join(ZIEL, name + '-en.mp4'));
  }
  await browser.close();
  server.close();
  console.log('\nFertig. Die Website liest die Videos unter demos/vorschau/ - dort landen sie beim Hochladen von selbst.');
})();
