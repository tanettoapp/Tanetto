/* Tanetto: keeps the daily postcard game (/where and its language pages) playable without a connection. Only the game's own files
   are stored, in the cache "where-1"; the web app (/app/) and the rest of the site are never touched. */
const C = "where-1", MINE = /\/(where[^/]*$|site\/(where|t)\.js$|site\/where\/|site\/img\/where\/|site\/img\/(icon-80|badge-)|site\/fonts\/|fonts\/|caveat-700)/;
const mine = (u) => { const x = new URL(u, self.registration.scope); return x.origin === location.origin && MINE.test(x.pathname); };
const key = (u) => { const x = new URL(u, self.registration.scope); return x.origin + x.pathname; };
async function trim(c) { const k = (await c.keys()).filter((r) => /img\/where\/[0-9a-f]{10}/.test(r.url)); for (const r of k.slice(0, -40)) await c.delete(r); }
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", (e) => e.waitUntil(self.clients.claim()));
self.addEventListener("message", (e) => e.waitUntil((async () => {
  const c = await caches.open(C);
  await Promise.all((Array.isArray(e.data) ? e.data : []).filter(mine).map(async (u) => { if (!(await c.match(key(u)))) { try { const r = await fetch(key(u)); if (r.ok) await c.put(key(u), r); } catch (x) { /* later */ } } }));
  await trim(c);
})()));
self.addEventListener("fetch", (e) => {
  const r = e.request;
  if (r.method !== "GET" || !mine(r.url)) return;
  const still = /\.(webp|woff2)$/.test(new URL(r.url).pathname); /* pictures and fonts never change under the same name */
  e.respondWith((async () => {
    const c = await caches.open(C), hit = await c.match(key(r.url));
    if (still && hit) return hit;
    try { const n = await fetch(r); if (n.ok && !n.redirected) e.waitUntil(c.put(key(r.url), n.clone())); return n; } catch (x) { if (hit) return hit; throw x; }
  })());
});
