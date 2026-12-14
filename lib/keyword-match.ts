// Unicode-aware keyword matching for automations.
// JS `\b` only understands ASCII word characters, so a rule like `\bشوق\b` never matches
// Arabic text. This helper normalizes Arabic spelling variants and checks word boundaries
// with Unicode letter classes instead.

export function normalizeText(input: string): string {
  return (input || "")
    .toLowerCase()
    .normalize("NFKC")
    .replace(/[ً-ٰٟۖ-ۭ]/g, "") // tashkeel / Quranic marks
    .replace(/ـ/g, "") // tatweel (شـوق)
    .replace(/[أإآٱ]/g, "ا")
    .replace(/ى/g, "ي")
    .replace(/ؤ/g, "و")
    .replace(/ئ/g, "ي")
    .replace(/ة/g, "ه")
    .replace(/(\p{L})\1{2,}/gu, "$1") // stretched words: شوووق -> شوق
    .replace(/\s+/g, " ")
    .trim()
}

const escapeRegExp = (s: string) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")
const isArabic = (s: string) => /[؀-ۿ]/.test(s)

/** True if `text` contains `keyword` as a whole word (Arabic: also with ال / و / ب / ل prefixes). */
export function matchesKeyword(text: string, keyword: string): boolean {
  const k = normalizeText(keyword)
  if (!k) return false
  const t = normalizeText(text)
  const prefix = isArabic(k) ? "(?:و|ف|ب|ل)?(?:ال)?" : ""
  const re = new RegExp(`(?<![\\p{L}\\p{N}])${prefix}${escapeRegExp(k)}(?![\\p{L}\\p{N}])`, "u")
  return re.test(t)
}

/** `triggerValue` is the comma-separated keyword list stored on the automation (Arabic comma also accepted). */
export function matchesAnyKeyword(text: string, triggerValue: string | null | undefined): boolean {
  if (!triggerValue) return false
  return triggerValue
    .split(/[,،]/)
    .map((k) => k.trim())
    .filter(Boolean)
    .some((k) => matchesKeyword(text, k))
}
