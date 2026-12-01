"""
Sentiment Evolution Tracker (Module 6 upgrade).
Uses VADER if available with a lexicon fallback, plus temporal anomaly detection.
"""
from statistics import mean, stdev

try:
    from nltk.sentiment import SentimentIntensityAnalyzer
    VADER_OK = True
except ImportError:
    VADER_OK = False

POS_LEX = {"good", "great", "excellent", "growth", "profit", "success", "win", "positive", "record", "optimism", "surge"}
NEG_LEX = {"bad", "loss", "crisis", "decline", "drop", "fail", "failure", "negative", "risk", "layoff", "crash"}


class SentimentEvolutionTracker:
    """Analyzes article sentiment and tracks shifts across dates."""

    def __init__(self):
        self.sia = None
        if VADER_OK:
            try:
                self.sia = SentimentIntensityAnalyzer()
            except LookupError:
                self.sia = None

    def analyze_sentiment(self, article_text: str):
        text = article_text or ""
        if self.sia is not None:
            scores = self.sia.polarity_scores(text)
            compound = scores["compound"]
        else:
            words = set(text.lower().split())
            pos = len(words & POS_LEX)
            neg = len(words & NEG_LEX)
            compound = (pos - neg) / max(pos + neg, 1)
            scores = {"pos": round(pos / max(len(words), 1), 3), "neg": round(neg / max(len(words), 1), 3), "neu": 1.0, "compound": round(compound, 4)}

        if compound >= 0.05:
            label = "Positive"
        elif compound <= -0.05:
            label = "Negative"
        else:
            label = "Neutral"

        return {
            "label": label,
            "compound": round(float(compound), 4),
            "scores": scores,
        }

    def track_sentiment_over_time(self, articles_with_dates):
        timeline = []
        for date_str, text in articles_with_dates:
            res = self.analyze_sentiment(text)
            timeline.append({"date": str(date_str), "compound": res["compound"], "label": res["label"]})
        return timeline

    def detect_sentiment_anomalies(self, timeline, z_threshold: float = 1.5):
        if len(timeline) < 3:
            return []
        vals = [item["compound"] for item in timeline]
        mu = mean(vals)
        sigma = stdev(vals) or 1e-6
        anomalies = []
        for item in timeline:
            z = abs(item["compound"] - mu) / sigma
            if z >= z_threshold:
                anomalies.append({**item, "z_score": round(z, 2)})
        return anomalies
