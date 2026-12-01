"""
Cross-Lingual Analyzer: compares sentiment and entity coverage across language sources.
"""
from src.multilingual.language_detector import LanguageDetector
from src.multilingual.translator import TranslatorService
from src.analysis.sentiment_analyzer import SentimentEvolutionTracker


class CrossLingualAnalyzer:
    """Compares news coverage across multiple languages."""

    def __init__(self):
        self.detector = LanguageDetector()
        self.translator = TranslatorService()
        self.sentiment = SentimentEvolutionTracker()

    def compare_sources(self, articles):
        report = []
        for art in articles:
            lang_info = self.detector.detect_language(art)
            lang = lang_info["language"]
            translated = self.translator.translate_text(art, source_lang=lang, target_lang="en")
            sent = self.sentiment.analyze_sentiment(translated["translated_text"])
            report.append({
                "detected_language": lang,
                "confidence": lang_info["confidence"],
                "sentiment": sent["label"],
                "compound": sent["compound"],
                "translation_status": translated["status"],
            })
        return report
