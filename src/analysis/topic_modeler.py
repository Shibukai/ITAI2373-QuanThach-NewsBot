"""
Topic Modeling & Discovery Engine (Module 9 upgrade).
"""
from collections import defaultdict, Counter
import numpy as np
try:
    from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
    from sklearn.decomposition import LatentDirichletAllocation, NMF
    SKLEARN_OK = True
except ImportError:
    SKLEARN_OK = False

from src.data_processing.text_preprocessor import TextPreprocessor


class TopicDiscoveryEngine:
    def __init__(self, n_topics: int = 5, method: str = "lda"):
        self.n_topics = n_topics
        self.method = method.lower()
        self.preprocessor = TextPreprocessor()
        self.vectorizer = None
        self.model = None
        self.fallback_words = []
        self.is_fitted = False

    def fit_transform(self, documents):
        processed = [self.preprocessor.preprocess_text(d) for d in documents]
        if not SKLEARN_OK:
            counts = Counter(" ".join(processed).split())
            self.fallback_words = [w for w, _ in counts.most_common(20)]
            self.is_fitted = True
            return np.ones((len(documents), self.n_topics)) / self.n_topics
        if self.method == "nmf":
            self.vectorizer = TfidfVectorizer(max_features=2000, stop_words="english")
            X = self.vectorizer.fit_transform(processed)
            self.model = NMF(n_components=self.n_topics, random_state=42)
        else:
            self.vectorizer = CountVectorizer(max_features=2000, stop_words="english")
            X = self.vectorizer.fit_transform(processed)
            self.model = LatentDirichletAllocation(n_components=self.n_topics, random_state=42)
        doc_topics = self.model.fit_transform(X)
        self.is_fitted = True
        return doc_topics

    def get_topic_words(self, topic_id: int, n_words: int = 8):
        if not self.is_fitted:
            return []
        if not SKLEARN_OK:
            return self.fallback_words[:n_words]
        feature_names = self.vectorizer.get_feature_names_out()
        topic = self.model.components_[topic_id]
        top_indices = topic.argsort()[::-1][:n_words]
        return [str(feature_names[i]) for i in top_indices]

    def get_article_topics(self, article_text: str):
        if not self.is_fitted or not SKLEARN_OK:
            return {"dominant_topic": 0, "distribution": [1.0], "keywords": self.fallback_words[:5]}
        processed = self.preprocessor.preprocess_text(article_text)
        X = self.vectorizer.transform([processed])
        dist = self.model.transform(X)[0]
        total = dist.sum()
        if total > 0:
            dist = dist / total
        dom = int(np.argmax(dist))
        return {"dominant_topic": dom, "distribution": [round(float(x), 4) for x in dist], "keywords": self.get_topic_words(dom)}

    def track_topic_trends(self, articles_with_dates):
        if not articles_with_dates:
            return {}
        if not self.is_fitted:
            self.fit_transform([t for _, t in articles_with_dates])
        counts = defaultdict(lambda: defaultdict(int))
        for date_str, text in articles_with_dates:
            res = self.get_article_topics(text)
            counts[str(date_str)][f"Topic {res['dominant_topic']}"] += 1
        return {d: dict(c) for d, c in sorted(counts.items())}
