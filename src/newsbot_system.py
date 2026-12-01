"""
Unified NewsBot 2.0 System Orchestrator integrating Modules A, B, C, and D.
"""
from src.data_processing.data_validator import DataValidator
from src.analysis.classifier import AdvancedNewsClassifier
from src.analysis.topic_modeler import TopicDiscoveryEngine
from src.analysis.sentiment_analyzer import SentimentEvolutionTracker
from src.analysis.ner_extractor import EntityRelationshipMapper
from src.language_models.summarizer import IntelligentSummarizer
from src.language_models.embeddings import SemanticSearchEngine
from src.language_models.generator import ContentEnhancer
from src.multilingual.language_detector import LanguageDetector
from src.multilingual.translator import TranslatorService
from src.conversation.query_processor import QueryProcessor
from src.conversation.response_generator import ResponseGenerator


class NewsBot2System:
    """End-to-end orchestrator for NewsBot Intelligence System 2.0."""

    def __init__(self):
        self.validator = DataValidator()
        self.classifier = AdvancedNewsClassifier()
        self.topic_engine = TopicDiscoveryEngine()
        self.sentiment_tracker = SentimentEvolutionTracker()
        self.entity_mapper = EntityRelationshipMapper()
        self.summarizer = IntelligentSummarizer()
        self.search_engine = SemanticSearchEngine()
        self.enhancer = ContentEnhancer()
        self.lang_detector = LanguageDetector()
        self.translator = TranslatorService()
        self.query_processor = QueryProcessor(self)
        self.response_generator = ResponseGenerator()
        self.indexed_articles = []

    def index_corpus(self, articles):
        valid, _ = self.validator.validate_batch(articles)
        self.indexed_articles = valid
        if valid:
            self.search_engine.index_documents(valid)
            if len(valid) >= 3:
                self.topic_engine.fit_transform(valid)
        return len(valid)

    def analyze_article(self, article_text: str):
        ok, msg = self.validator.validate_article(article_text)
        if not ok:
            return {"error": msg}

        lang_info = self.lang_detector.detect_language(article_text)
        working_text = article_text
        translation_info = {"status": "unchanged", "translated_text": article_text}
        if lang_info["language"] not in ("en", "unknown"):
            translation_info = self.translator.translate_text(article_text, source_lang=lang_info["language"], target_lang="en")
            working_text = translation_info["translated_text"]

        classification = self.classifier.predict_with_confidence(working_text)
        sentiment = self.sentiment_tracker.analyze_sentiment(working_text)
        entities = self.entity_mapper.extract_entities(working_text)
        topics = self.topic_engine.get_article_topics(working_text)
        summary = self.summarizer.summarize_article(working_text, summary_type="balanced")
        bias_check = self.enhancer.detect_bias_signals(working_text)

        result = {
            "success": True,
            "language": lang_info,
            "translation_status": translation_info["status"],
            "classification": classification,
            "sentiment": sentiment,
            "entities": entities,
            "topics": topics,
            "summary": summary,
            "bias_check": bias_check,
            "statistics": {
                "word_count": len(article_text.split()),
                "character_count": len(article_text),
            },
        }
        result["enhancements"] = self.enhancer.enhance_article(result)
        return result

    def ask(self, user_query: str):
        parsed = self.query_processor.process(user_query)
        reply = self.response_generator.generate(parsed)
        return {"query_info": parsed, "response": reply}
