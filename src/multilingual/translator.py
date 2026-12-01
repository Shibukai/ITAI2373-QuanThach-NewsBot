"""
Translation Service Wrapper (Module 11).
Uses deep-translator (GoogleTranslator) when online/installed, with graceful offline fallback.
"""
try:
    from deep_translator import GoogleTranslator
    TRANSLATOR_OK = True
except ImportError:
    TRANSLATOR_OK = False


class TranslatorService:
    """Translates non-English news articles to English for unified NLP analysis."""

    def translate_text(self, text: str, source_lang: str = "auto", target_lang: str = "en"):
        if not text:
            return {"translated_text": "", "source_lang": source_lang, "target_lang": target_lang, "status": "empty"}
        if source_lang == target_lang:
            return {"translated_text": text, "source_lang": source_lang, "target_lang": target_lang, "status": "unchanged"}
        if TRANSLATOR_OK:
            try:
                out = GoogleTranslator(source=source_lang, target=target_lang).translate(text[:4500])
                return {"translated_text": out, "source_lang": source_lang, "target_lang": target_lang, "status": "translated"}
            except Exception as exc:
                return {"translated_text": text, "source_lang": source_lang, "target_lang": target_lang, "status": f"fallback ({exc})"}
        return {"translated_text": text, "source_lang": source_lang, "target_lang": target_lang, "status": "offline_passthrough"}
