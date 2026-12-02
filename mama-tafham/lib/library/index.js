// يجمع المكتبة كاملة: المواقف، المبادئ، المصادر، الفئات، الجمل الجاهزة، الخطط.
const categories = require("./categories");
const principles = require("./principles");
const sources = require("./sources");
const phrases = require("./phrases");
const plans = require("./plans");
const situations = [1, 2, 3, 4, 5, 6, 7].flatMap((n) => require(`./situations-${n}`));
const VERSION = "1.0.0"; // غيّريه عند كل تحديث للمحتوى
module.exports = { version: VERSION, categories, principles, sources, situations, phrases, plans };
