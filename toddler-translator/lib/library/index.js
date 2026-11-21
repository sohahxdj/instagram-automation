// Assembles the full library served (to licensed users only) by /api/library.
const categories = require("./categories");
const principles = require("./principles");
const sources = require("./sources");

const situations = [
  ...require("./situations-1"),
  ...require("./situations-2"),
  ...require("./situations-3"),
  ...require("./situations-4"),
  ...require("./situations-5"),
  ...require("./situations-6"),
  ...require("./situations-7"),
];

// Bump when content changes so installed apps refresh their cached copy.
const VERSION = "1.0.0";

module.exports = { version: VERSION, categories, principles, sources, situations };
