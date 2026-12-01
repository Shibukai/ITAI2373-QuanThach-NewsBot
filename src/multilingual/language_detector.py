"""
Language Detection Module (Module 11).
Uses langdetect when installed, with a lightweight character/stopword heuristic fallback.
"""
try:
    from langdetect import detect_langs
    LANGDETECT_OK = True
except ImportError:
    LANGDETECT_OK = False

LANG_HINTS = {
    "es": {"el", "la", "los", "las", "de", "en", "que", "por", "para", "con"},
    "fr": {"le", "la", "les", "des", "est", "dans", "pour", "avec", "une"},
    "de": {"der", "die", "das", "und", "ist", "mit", "für", "auf", "ein"},
    "vi": {"của", "và", "là", "trong", "cho", "những", "người", "này"},
}


class LanguageDetector:
    """Detects the primary language of a news article with confidence."""

    def detect_language(self, text: str):
        if not text or not text.strip():
            return {"language": "unknown", "confidence": 0.0}
        if LANGDETECT_OK:
            try:
                preds = detect_langs(text)
                if preds:
                    return {"language": preds[0].lang, "confidence": round(float(preds[0].prob), 3)}
            except Exception:
                pass
        words = set(text.lower().split())
        best_lang, best_hits = "en", 0
        for lang, hints in LANG_HINTS.items():
            hits = len(words & hints)
            if hits > best_hits:
                best_lang, best_hits = lang, hits
        conf = 0.85 if best_hits >= 2 else 0.75
        return {"language": best_lang, "confidence": conf}
