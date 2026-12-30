// Offline cache. Other apps share this github.io origin, so only touch caches with our own prefix.
const PREFIX = 'physique-tracker-', CACHE = PREFIX + 'v10';
const FILES = ['./', './index.html', './manifest.json', './foods.json?v=6', './exercises.json?v=3', './tiers.json?v=1', './icon-180.png', './icon-192.png', './icon-512.png'];
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES.map(f => new Request(f, { cache: 'reload' })))).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith(PREFIX) && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const url = new URL(e.request.url), keep = (key, r) => { if (r.ok || r.type === 'opaque') { const c = r.clone(); e.waitUntil(caches.open(CACHE).then(x => x.put(key, c))); } return r; };
  // The page: network first so updates show, saved copy when offline.
  if (e.request.mode === 'navigate') return e.respondWith(fetch(e.request.url, { cache: 'no-cache' }).then(r => keep('./index.html', r)).catch(() => caches.open(CACHE).then(c => c.match('./index.html'))));
  if (url.origin === location.origin || /^fonts\.(googleapis|gstatic)\.com$/.test(url.host))
    e.respondWith(caches.open(CACHE).then(c => c.match(e.request)).then(hit => hit || fetch(e.request).then(r => keep(e.request, r))));
});
