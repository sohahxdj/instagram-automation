// Local dev server: serves public/ and routes /api/* to the same handlers Vercel runs.
// Usage: TOKEN_SECRET=... DEV_OPEN_ACCESS=1 node scripts/dev-server.js  (PORT defaults to 3030)
const http = require("http");
const fs = require("fs");
const path = require("path");

if (!process.env.TOKEN_SECRET) process.env.TOKEN_SECRET = "dev-secret-dev-secret-dev-secret";
const PUBLIC = path.join(__dirname, "..", "public");
const API = { "/api/activate": require("../api/activate"), "/api/library": require("../api/library") };
const TYPES = { ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".css": "text/css; charset=utf-8",
  ".json": "application/json", ".webmanifest": "application/manifest+json", ".png": "image/png", ".svg": "image/svg+xml", ".ico": "image/x-icon" };

http.createServer(async (req, res) => {
  const url = new URL(req.url, "http://localhost");
  if (API[url.pathname]) {
    try { await API[url.pathname](req, res); } catch (e) { console.error(e); res.statusCode = 500; res.end("error"); }
    return;
  }
  let file = path.normalize(path.join(PUBLIC, url.pathname === "/" ? "index.html" : url.pathname));
  if (!file.startsWith(PUBLIC)) { res.statusCode = 403; return res.end(); }
  fs.readFile(file, (err, data) => {
    if (err) { res.statusCode = 404; return res.end("Not found"); }
    res.setHeader("Content-Type", TYPES[path.extname(file)] || "application/octet-stream");
    res.end(data);
  });
}).listen(process.env.PORT || 3030, () => console.log(`Toddler Translator → http://localhost:${process.env.PORT || 3030}`));
