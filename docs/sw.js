// Service worker – wersja e5a5efb245
const CACHE = 'odkryj-e5a5efb245';
const CORE = ["./", "index.html", "manifest.webmanifest", "icon-192.png", "icon-512.png", "apple-touch-icon.png", "data/at.js?v=e5a5efb245", "data/cz.js?v=e5a5efb245", "data/it.js?v=e5a5efb245", "data/nl.js?v=e5a5efb245", "data/sk.js?v=e5a5efb245", "data/si.js?v=e5a5efb245", "data/de.js?v=e5a5efb245", "data/ee.js?v=e5a5efb245", "data/mt.js?v=e5a5efb245", "data/li.js?v=e5a5efb245", "data/lt.js?v=e5a5efb245"];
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
