"""
Query Processor: extracts filters (category, sentiment) and routes queries to NewsBot modules.
"""
from src.conversation.intent_classifier import IntentClassifier


class QueryProcessor:
    """Parses user queries and executes them against the indexed article store."""

    CATEGORIES = ["business", "entertainment", "politics", "sport", "tech"]
    SENTIMENTS = ["positive", "negative", "neutral"]

    def __init__(self, newsbot_system=None):
        self.newsbot = newsbot_system
        self.intent_clf = IntentClassifier()
        self.history = []

    def extract_filters(self, query: str):
        q = (query or "").lower()
        cat = next((c for c in self.CATEGORIES if c in q), None)
        if "technology" in q:
            cat = "tech"
        if "sports" in q:
            cat = "sport"
        sent = next((s for s in self.SENTIMENTS if s in q), None)
        return {"category": cat, "sentiment": sent}

    def process(self, user_query: str):
        intent_res = self.intent_clf.classify(user_query)
        filters = self.extract_filters(user_query)
        self.history.append({"query": user_query, "intent": intent_res["intent"], "filters": filters})
        matches = []
        if self.newsbot is not None and hasattr(self.newsbot, "search_engine"):
            matches = self.newsbot.search_engine.search(user_query, top_k=3)
        return {
            "intent": intent_res["intent"],
            "confidence": intent_res["confidence"],
            "filters": filters,
            "matches": matches,
        }
