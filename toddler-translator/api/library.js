// GET /api/library  (Authorization: Bearer <token>) → full situation library
const { verifyToken } = require("../lib/auth");
const { send } = require("../lib/http");
const library = require("../lib/library");

module.exports = async (req, res) => {
  const auth = req.headers.authorization || "";
  const token = auth.startsWith("Bearer ") ? auth.slice(7) : "";
  if (!verifyToken(token)) return send(res, 401, { error: "Please unlock the app with your purchase key." });
  return send(res, 200, library, { "Cache-Control": "private, no-store" });
};
