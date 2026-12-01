"""
Intent Classifier for the NewsBot 2.0 Conversational Interface (Module 12).
"""


class IntentClassifier:
    """Classifies natural language user queries into actionable intents."""

    INTENT_KEYWORDS = {
        "summarize": ["summarize", "summary", "tldr", "brief", "recap"],
        "sentiment": ["sentiment", "tone", "positive", "negative", "mood", "feeling"],
        "topic": ["topic", "theme", "trending", "trend", "about"],
        "search": ["find", "search", "show", "articles", "news", "look up"],
        "compare": ["compare", "versus", "vs", "difference", "across"],
    }

    def classify(self, query: str):
        q = (query or "").lower()
        scores = {}
        for intent, kws in self.INTENT_KEYWORDS.items():
            scores[intent] = sum(1 for k in kws if k in q)
        best = max(scores, key=scores.get)
        if scores[best] == 0:
            return {"intent": "search", "confidence": 0.5}
        return {"intent": best, "confidence": min(0.95, 0.65 + 0.1 * scores[best])}
