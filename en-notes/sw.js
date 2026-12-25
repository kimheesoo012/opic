/* 영어 노트 서비스 워커
   - 화면·내용: 네트워크 먼저(새 내용이 바로 보이게), 4초 넘게 걸리거나 끊기면 저장본
   - 소리(au/*.mp3): 저장본 먼저. 아이폰은 소리를 조각(Range)으로 달라고 하므로 206으로 잘라 준다.
     같은 이름의 소리를 새로 만들었을 때는 AU 이름의 숫자를 올릴 것 */
const CACHE = 'en-notes-v2', AU = 'en-notes-au-2';
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(CACHE).then(c => c.addAll(['./', 'data.json', 'manifest.webmanifest'])).catch(() => {})); });
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('en-notes') && k !== CACHE && k !== AU).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
const part = async (req, res) => {
  const m = /^bytes=(\d*)-(\d*)$/.exec(req.headers.get('range') || '');
  if (!m) return res;
  const b = await res.arrayBuffer(), n = b.byteLength;
  const s = m[1] ? +m[1] : Math.max(0, n - +m[2]), t = m[1] && m[2] ? Math.min(+m[2], n - 1) : n - 1;
  if (s >= n) return new Response(null, { status: 416, headers: { 'Content-Range': 'bytes */' + n } });
  return new Response(b.slice(s, t + 1), { status: 206, headers: { 'Content-Type': 'audio/mpeg', 'Accept-Ranges': 'bytes', 'Content-Range': `bytes ${s}-${t}/${n}`, 'Content-Length': String(t - s + 1) } });
};
const audio = async req => {
  const url = req.url.split('?')[0], c = await caches.open(AU);
  let r = await c.match(url);
  if (!r) {
    r = await fetch(url, { cache: 'no-cache' });
    if (!r.ok) return r;
    try { await c.put(url, r.clone()); } catch (e) {}
  }
  return part(req, r);
};
const page = async req => {
  const old = () => caches.match(req, { ignoreSearch: true });
  const net = fetch(req, { cache: 'no-cache' }).then(res => {
    if (res && (res.ok || res.type === 'opaque')) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)).catch(() => {}); }
    return res;
  });
  const slow = new Promise(ok => setTimeout(async () => { const o = await old(); if (o) ok(o); }, 4000));
  try { return await Promise.race([net, slow]); }
  catch (e) { const o = await old(); if (o) return o; throw e; }
};
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  e.respondWith(/\/au\/[^/]+\.mp3$/.test(new URL(req.url).pathname) ? audio(req) : page(req));
});
