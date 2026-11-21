// Access tokens: lifetime, signed with TOKEN_SECRET (HMAC-SHA256). No database needed.
const crypto = require("crypto");

function secret() {
  const s = process.env.TOKEN_SECRET;
  if (!s || s.length < 24) throw new Error("TOKEN_SECRET env var missing or too short (min 24 chars)");
  return s;
}
const b64 = (buf) => Buffer.from(buf).toString("base64url");
const sign = (data) => b64(crypto.createHmac("sha256", secret()).update(data).digest());

// Changing TOKEN_VERSION signs everyone out (they re-enter their key once).
function issueToken(licenseKey) {
  const payload = b64(JSON.stringify({
    k: crypto.createHash("sha256").update(String(licenseKey)).digest("hex").slice(0, 16),
    v: process.env.TOKEN_VERSION || "1",
    iat: Date.now(),
  }));
  return `${payload}.${sign(payload)}`;
}

function verifyToken(token) {
  if (!token || typeof token !== "string" || !token.includes(".")) return null;
  const [payload, sig] = token.split(".");
  const expected = sign(payload);
  if (sig.length !== expected.length || !crypto.timingSafeEqual(Buffer.from(sig), Buffer.from(expected))) return null;
  try {
    const data = JSON.parse(Buffer.from(payload, "base64url").toString());
    if (data.v !== (process.env.TOKEN_VERSION || "1")) return null;
    return data;
  } catch { return null; }
}

module.exports = { issueToken, verifyToken };
