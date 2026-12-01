"""
Enhanced News Classifier for NewsBot 2.0.
"""
import numpy as np
try:
    from sklearn.naive_bayes import MultinomialNB
    from sklearn.linear_model import LogisticRegression
    from sklearn.ensemble import VotingClassifier
    SKLEARN_OK = True
except ImportError:
    SKLEARN_OK = False

from src.data_processing.text_preprocessor import TextPreprocessor
from src.data_processing.feature_extractor import FeatureExtractor


class AdvancedNewsClassifier:
    def __init__(self, use_ensemble: bool = True):
        self.preprocessor = TextPreprocessor()
        self.feature_extractor = FeatureExtractor(min_df=1, max_df=1.0)
        self.use_ensemble = use_ensemble
        if SKLEARN_OK:
            self.model = VotingClassifier(
                estimators=[("nb", MultinomialNB()), ("lr", LogisticRegression(max_iter=1000, random_state=42))],
                voting="soft",
            ) if use_ensemble else MultinomialNB()
        else:
            self.model = None
        self.classes_ = []
        self.is_trained = False

    def train(self, texts, labels):
        processed = [self.preprocessor.preprocess_text(t) for t in texts]
        X = self.feature_extractor.fit_transform(processed, raw_texts=texts)
        if SKLEARN_OK and self.model is not None:
            self.model.fit(X, labels)
            self.classes_ = list(self.model.classes_)
        else:
            self.classes_ = sorted(set(labels))
        self.is_trained = True
        return self

    def predict_with_confidence(self, article_text: str, multi_label_threshold: float = 0.25):
        if not self.is_trained or not SKLEARN_OK:
            return self._keyword_fallback(article_text)
        processed = self.preprocessor.preprocess_text(article_text)
        X = self.feature_extractor.transform([processed], raw_texts=[article_text])
        probs = self.model.predict_proba(X)[0]
        ranked = sorted(zip(self.classes_, probs), key=lambda x: x[1], reverse=True)
        primary_cat, primary_conf = ranked[0]
        multi_labels = [c for c, p in ranked if p >= multi_label_threshold]
        return {
            "category": primary_cat,
            "confidence": round(float(primary_conf), 4),
            "multi_labels": multi_labels or [primary_cat],
            "all_scores": {c: round(float(p), 4) for c, p in ranked},
            "explanation": self.explain_prediction(article_text),
        }

    def explain_prediction(self, article_text: str, top_k: int = 5):
        if not self.is_trained or not SKLEARN_OK or self.feature_extractor.vectorizer is None:
            return []
        processed = self.preprocessor.preprocess_text(article_text)
        vec = self.feature_extractor.vectorizer
        tfidf_row = vec.transform([processed]).toarray()[0]
        feature_names = vec.get_feature_names_out()
        top_idx = np.argsort(tfidf_row)[::-1][:top_k]
        return [{"term": str(feature_names[i]), "weight": round(float(tfidf_row[i]), 4)} for i in top_idx if tfidf_row[i] > 0]

    def _keyword_fallback(self, text: str):
        t = (text or "").lower()
        rules = {
            "tech": ["ai", "software", "tech", "apple", "google", "computer", "chip", "cloud"],
            "business": ["market", "economy", "stock", "revenue", "company", "profit", "bank"],
            "sport": ["game", "match", "team", "player", "goal", "tournament", "league"],
            "politics": ["election", "government", "policy", "senate", "president", "vote"],
            "entertainment": ["film", "movie", "music", "album", "actor", "award", "show"],
        }
        scores = {cat: sum(1 for w in kws if w in t) for cat, kws in rules.items()}
        total = sum(scores.values())
        if total == 0:
            return {"category": "general", "confidence": 0.5, "multi_labels": ["general"], "all_scores": {}, "explanation": []}
        norm = {k: round(v / total, 4) for k, v in scores.items()}
        best = max(norm, key=norm.get)
        return {"category": best, "confidence": norm[best], "multi_labels": [best], "all_scores": norm, "explanation": []}
