// Validates a purchase key. Supports:
//  1. Gumroad license keys (GUMROAD_PRODUCT_ID) — recommended for the $37 lifetime product.
//  2. Manual codes in ACCESS_CODES (comma-separated) — for gifts, influencers, testing.
//  3. DEV_OPEN_ACCESS=1 — accepts any key (local development only).

const MAX_ACTIVATIONS = parseInt(process.env.MAX_ACTIVATIONS || "5", 10);

async function verifyGumroad(key) {
  const productId = process.env.GUMROAD_PRODUCT_ID;
  if (!productId) return { ok: false, reason: "not_configured" };
  const body = new URLSearchParams({ product_id: productId, license_key: key, increment_uses_count: "true" });
  let data;
  try {
    const res = await fetch("https://api.gumroad.com/v2/licenses/verify", { method: "POST", body });
    data = await res.json();
  } catch {
    return { ok: false, reason: "network" };
  }
  if (!data || !data.success) return { ok: false, reason: "invalid" };
  const p = data.purchase || {};
  if (p.refunded || p.chargebacked || p.disputed) return { ok: false, reason: "refunded" };
  if (data.uses > MAX_ACTIVATIONS) return { ok: false, reason: "too_many_devices" };
  return { ok: true };
}

async function verifyLicense(rawKey) {
  const key = String(rawKey || "").trim();
  if (key.length < 4 || key.length > 100) return { ok: false, reason: "invalid" };
  if (process.env.DEV_OPEN_ACCESS === "1") return { ok: true };

  const manual = (process.env.ACCESS_CODES || "").split(",").map((s) => s.trim().toUpperCase()).filter(Boolean);
  if (manual.includes(key.toUpperCase())) return { ok: true };

  return verifyGumroad(key);
}

module.exports = { verifyLicense };
