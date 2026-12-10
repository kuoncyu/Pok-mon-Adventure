// 資料包服務工作者（Service Worker）
// 作用：把「已下載到本機（Cache Storage：pk-assets）」的圖檔與音樂提供給遊戲讀取。
// 檔案的下載／更新／移除由頁面（index.html 的 packSync）依 manifest.json 管理；
// 這裡只負責「有就從本機給，沒有就走網路」。
const CACHE = 'pk-assets';
const BASE = new URL('./', self.registration.scope).pathname;

self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));

self.addEventListener('fetch', e => {
  const q = e.request, u = new URL(q.url);
  if (q.method !== 'GET' || u.origin !== self.location.origin) return;
  if (u.searchParams.has('pkdl')) return;                       // 下載資料包本身的請求：一律走網路
  if (!u.pathname.startsWith(BASE + 'image/') && !u.pathname.startsWith(BASE + 'music/')) return;
  e.respondWith((async () => {
    try {
      const c = await caches.open(CACHE);
      const r = await c.match(u.origin + u.pathname);
      if (!r) return fetch(q);                                  // 清單外的檔案（例如選用的 title.mp4）照常走網路
      const rg = q.headers.get('range');
      if (!rg) return r;
      // 音樂／影片會用 Range 請求：從本機檔案切出對應區段（Safari 必須支援 206）
      const m = /bytes=(\d*)-(\d*)/.exec(rg);
      if (!m) return r;
      const buf = await r.arrayBuffer(), total = buf.byteLength;
      let a = m[1] ? +m[1] : 0, b = m[2] ? +m[2] : total - 1;
      if (!m[1] && m[2]) { a = Math.max(0, total - +m[2]); b = total - 1; }
      b = Math.min(b, total - 1);
      if (a > b) return new Response(null, { status: 416, headers: { 'Content-Range': 'bytes */' + total } });
      return new Response(buf.slice(a, b + 1), {
        status: 206, statusText: 'Partial Content',
        headers: {
          'Content-Type': r.headers.get('Content-Type') || 'application/octet-stream',
          'Content-Range': 'bytes ' + a + '-' + b + '/' + total,
          'Content-Length': String(b - a + 1),
          'Accept-Ranges': 'bytes'
        }
      });
    } catch (err) { return fetch(q); }
  })());
});
