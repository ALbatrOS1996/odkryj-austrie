// Service worker – wersja 673abb0bb4
const CACHE = 'odkryj-673abb0bb4';
const CORE = ["./", "index.html", "manifest.webmanifest", "icon-192.png", "icon-512.png", "apple-touch-icon.png", "data/at.js?v=673abb0bb4", "data/cz.js?v=673abb0bb4", "data/it.js?v=673abb0bb4", "data/nl.js?v=673abb0bb4", "data/sk.js?v=673abb0bb4", "data/si.js?v=673abb0bb4", "data/de.js?v=673abb0bb4", "data/ee.js?v=673abb0bb4", "data/mt.js?v=673abb0bb4"];
self.addEventListener('install', (e) => { e.waitUntil(caches.open(CACHE).then((c) => c.addAll(CORE)).then(() => self.skipWaiting())); });
self.addEventListener('activate', (e) => { e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== CACHE).map((k) => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', (e) => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin === location.origin) {
    // najpierw sieć (świeża wersja), potem pamięć podręczna
    e.respondWith(fetch(req).then((r) => { const cp = r.clone(); caches.open(CACHE).then((c) => c.put(req, cp)); return r; }).catch(() => caches.match(req).then((r) => r || caches.match('index.html'))));
  } else if (url.host.includes('fonts.')) {
    e.respondWith(caches.match(req).then((r) => r || fetch(req).then((res) => { const cp = res.clone(); caches.open(CACHE).then((c) => c.put(req, cp)); return res; })));
  }
});
