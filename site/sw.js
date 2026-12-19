// Service worker Skor ObGyn: simpan semua berkas agar bisa dibuka tanpa internet.
// Naikkan VERSI setiap kali index.html diperbarui supaya iPhone mengambil versi baru.
const VERSI = 'skor-obgyn-v1.0-1';
const BERKAS = ['./', './index.html', './manifest.webmanifest', './apple-touch-icon.png',
  './ikon-192.png', './ikon-512.png', './ikon-maskable-512.png', './favicon-32.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSI).then(c => c.addAll(BERKAS)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(ks => Promise.all(ks.filter(k => k !== VERSI).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  // Halaman utama: coba jaringan dulu (agar pembaruan cepat masuk), kalau offline pakai simpanan.
  if (req.mode === 'navigate') {
    e.respondWith(fetch(req).then(r => {
      const salin = r.clone();
      caches.open(VERSI).then(c => c.put('./index.html', salin));
      return r;
    }).catch(() => caches.match('./index.html')));
    return;
  }
  // Berkas sendiri dan font Google: pakai simpanan dulu, ambil dari jaringan bila belum ada.
  const font = url.hostname === 'fonts.googleapis.com' || url.hostname === 'fonts.gstatic.com';
  if (url.origin !== location.origin && !font) return;
  e.respondWith(caches.match(req).then(ada => ada || fetch(req).then(r => {
    if (r.ok || r.type === 'opaque') { const salin = r.clone(); caches.open(VERSI).then(c => c.put(req, salin)); }
    return r;
  })));
});
