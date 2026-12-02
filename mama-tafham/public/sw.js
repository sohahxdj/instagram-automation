// Offline support: cache the app shell. The library itself is cached by the app in localStorage.
const CACHE = "mt-shell-v1";
const SHELL = ["/", "/index.html", "/css/app.css", "/js/app.js", "/js/library.js", "/js/search.js", "/js/safety.js", "/manifest.webmanifest", "/fonts/fonts.css", "/fonts/plex-arabic-400.woff2", "/fonts/plex-arabic-600.woff2", "/fonts/plex-arabic-700.woff2", "/icons/icon-192.png"];

self.addEventListener("install", (e) => { e.waitUntil(caches.open(CACHE).then((c) => c.addAll(SHELL)).then(() => self.skipWaiting())); });
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", (e) => {
  const url = new URL(e.request.url);
  if (e.request.method !== "GET" || url.origin !== location.origin || url.pathname.startsWith("/api/")) return;
  // Network first (fresh updates), fall back to cache when offline.
  e.respondWith(
    fetch(e.request).then((res) => {
      const copy = res.clone();
      if (res.ok) caches.open(CACHE).then((c) => c.put(e.request, copy));
      return res;
    }).catch(() => caches.match(e.request).then((r) => r || caches.match("/index.html")))
  );
});
