// POST /api/activate  { key } → { token }
const { verifyLicense } = require("../lib/license");
const { issueToken } = require("../lib/auth");
const { readJson, send } = require("../lib/http");

const MESSAGES = {
  invalid: "That key didn't work. Copy it exactly from your purchase email.",
  refunded: "This purchase was refunded, so the key is no longer active.",
  too_many_devices: "This key has been activated on too many devices. Contact support.",
  network: "We couldn't reach the license server. Please try again in a minute.",
  not_configured: "Store not configured yet. Contact support.",
};

module.exports = async (req, res) => {
  if (req.method !== "POST") return send(res, 405, { error: "Method not allowed" });
  const { key } = await readJson(req);
  const result = await verifyLicense(key);
  if (!result.ok) return send(res, 401, { error: MESSAGES[result.reason] || MESSAGES.invalid });
  return send(res, 200, { token: issueToken(key) });
};
