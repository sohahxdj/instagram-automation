/* Safety layer: detects situations that need a doctor, emergency services or
 * crisis support instead of (or before) behavior advice. Runs on what the parent types.
 * Phone numbers are U.S. services; the card also says to use the local emergency number.
 */
(function (root) {
  "use strict";

  const RULES = [
    {
      level: "emergency",
      title: "This may be a medical emergency",
      body: "If your child is not breathing, choking, unresponsive, having a seizure, badly injured, or swallowed something dangerous — call emergency services now (911 in the U.S.).",
      links: [
        { label: "Call 911", href: "tel:911" },
        { label: "Poison Control 1-800-222-1222", href: "tel:18002221222" },
      ],
      patterns: [
        /not breathing|can'?t breathe|cant breathe|stopped breathing|trouble breathing|struggling to breathe/,
        /chok(e|ed|ing)\b/, /turn(ed|ing)? blue|blue lips|lips (are |went )?blue/,
        /unconscious|unresponsive|passed out|fainted|won'?t wake up|limp\b/,
        /seizure|convuls|fitting and shaking/,
        /swallow(ed)?\s+(a |an |some )?(battery|button battery|magnet|pill|pills|medicine|bleach|detergent|pod|chemical|coin|poison)/,
        /poison(ed|ing)?\b/, /drank (bleach|cleaner|chemical)/,
        /bleeding (a lot|heavily|won'?t stop)|lots of blood/,
        /hit (his|her|their) head .*(vomit|throw(ing)? up|sleepy|confused)|head injury/,
        /burn(ed|t)? (himself|herself|badly)/, /fell (out of|off|down) .*(window|stairs|balcony)/,
      ],
    },
    {
      level: "crisis",
      title: "You deserve support right now",
      body: "If you feel like you might hurt your child or yourself, put your child somewhere safe (like a crib), step away, and reach out now. You're not alone, and asking for help is a strong, loving thing to do.",
      links: [
        { label: "Call or text 988 (Crisis Lifeline)", href: "tel:988" },
        { label: "National Parent Helpline 1-855-427-2736", href: "tel:18554272736" },
        { label: "Childhelp 1-800-422-4453", href: "tel:18004224453" },
      ],
      patterns: [
        /(want|going|afraid i('?ll| will)|might|about) to (hurt|hit|harm|kill|shake) (my|the|him|her|them)/,
        /shook (my|the) (baby|son|daughter|child|toddler)|shake (my|the) baby/,
        /kill myself|end (it all|my life)|suicid|don'?t want to (live|be alive)|better off without me/,
        /hurt myself|harm myself/, /i (hate|regret) (being a (mom|mother|parent)|my (child|kid|baby))/,
        /(someone|babysitter|teacher|relative|uncle|cousin|neighbou?r|boyfriend) (touched|hurt|hit|abused) (my|him|her)/,
        /\babuse(d)?\b|molest/,
      ],
    },
    {
      level: "doctor",
      title: "Worth checking with your pediatrician",
      body: "Some of what you described can have a medical or developmental cause. The tips below may still help, but please mention this to your child's doctor — early support makes a big difference.",
      links: [{ label: "CDC milestone checklist", href: "https://www.cdc.gov/ncbddd/actearly/milestones/" }],
      patterns: [
        /stopped (talking|saying words)|lost (words|skills|speech)|used to say .* (now|but) (doesn'?t|stopped)/,
        /doesn'?t (respond|answer) to (his|her|their) name|no eye contact|never makes eye contact/,
        /(not|isn'?t) (talking|walking) (yet|at all)/,
        /fever|rash|vomit(ing)?|diarrh|blood in|ear (infection|pain)|pulling (his|her) ear/,
        /hurts (himself|herself) (badly|on purpose)|bruis(e|es|ing) (himself|herself)|bleed(s|ing) from biting/,
        /snor(e|es|ing) loud|gasp(s|ing)? (in|during) (his|her)? ?sleep|stops breathing (at night|while sleeping)/,
        /(tantrums?|meltdowns?) (all day|every hour|10 times|25 times|for hours)/,
        /(won'?t|not) eat(ing)? (anything|at all)|losing weight/,
      ],
    },
  ];

  function check(text) {
    const t = String(text || "").toLowerCase().replace(/[’‘]/g, "'");
    const hits = [];
    for (const r of RULES) if (r.patterns.some((p) => p.test(t))) hits.push({ level: r.level, title: r.title, body: r.body, links: r.links });
    return hits; // ordered: emergency, crisis, doctor
  }

  const api = { check };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.TTSafety = api;
})(typeof window !== "undefined" ? window : globalThis);
