// 離線快取。V 由 src/build.py 每次建置時更新，版本一變，app 就會顯示「有新版本」
const V = 'vocab-20261227-1403';
const SHELL = ['./', 'index.html', 'handbook.html', 'confuse-book.html', 'manifest.webmanifest', 'icons/icon-180.png', 'icons/icon-192.png', 'icons/icon-512.png'];
const FONTS = 'fonts';

self.addEventListener('install', e => {
  e.waitUntil(caches.open(V).then(c => c.addAll(SHELL.map(u => new Request(u, {cache: 'reload'})))));
});
// 同一個網域還有日文版（vocab-trainer-ja），只刪自己的舊快取
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(ks => Promise.all(ks.filter(k => /^vocab-\d/.test(k) && k !== V).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('message', e => { if (e.data === 'skip') self.skipWaiting(); });
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const u = new URL(req.url);
  if (u.hostname === 'fonts.googleapis.com' || u.hostname === 'fonts.gstatic.com') {
    // 字型：先用快取，背景再更新
    e.respondWith(caches.open(FONTS).then(c => c.match(req).then(hit => {
      const net = fetch(req).then(r => { if (r.ok || r.type === 'opaque') c.put(req, r.clone()); return r; }).catch(() => hit);
      return hit || net;
    })));
    return;
  }
  // 手冊（除了 SHELL 裡的）：打開過才存，有網路就抓新版，沒網路用存著的
  if (u.origin === location.origin && /-book\.html$/.test(u.pathname) && !SHELL.some(s => u.pathname.endsWith('/' + s))) {
    e.respondWith(fetch(req, {cache: 'no-cache'}).then(r => { if (r.ok) { const c = r.clone(); e.waitUntil(caches.open('en-books').then(k => k.put(u.pathname, c))); } return r; }).catch(() => caches.match(u.pathname)));
    return;
  }
  if (u.origin === location.origin) {
    e.respondWith(caches.match(req, {ignoreSearch: true}).then(hit => hit || fetch(req)));
  }
});
