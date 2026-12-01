"""
Feature extraction module combining TF-IDF n-grams with structural features.
"""
import numpy as np
try:
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.preprocessing import MinMaxScaler
    SKLEARN_OK = True
except ImportError:
    SKLEARN_OK = False


class FeatureExtractor:
    def __init__(self, max_features: int = 5000, ngram_range=(1, 2), min_df: int = 1, max_df: float = 0.95):
        self.vectorizer = TfidfVectorizer(max_features=max_features, ngram_range=ngram_range, min_df=min_df, max_df=max_df) if SKLEARN_OK else None
        self.scaler = MinMaxScaler() if SKLEARN_OK else None
        self.is_fitted = False

    def _structural_features(self, raw_texts):
        feats = []
        for t in raw_texts:
            s = str(t or "")
            words = s.split()
            feats.append([len(s), len(words), sum(1 for c in s if c.isupper()) / max(len(s), 1), s.count("!") + s.count("?")])
        return np.array(feats, dtype=float)

    def fit_transform(self, processed_texts, raw_texts=None):
        if raw_texts is None:
            raw_texts = processed_texts
        if not SKLEARN_OK:
            self.is_fitted = True
            return self._structural_features(raw_texts)
        tfidf = self.vectorizer.fit_transform(processed_texts).toarray()
        struct = self.scaler.fit_transform(self._structural_features(raw_texts))
        self.is_fitted = True
        return np.hstack([tfidf, struct])

    def transform(self, processed_texts, raw_texts=None):
        if not self.is_fitted:
            raise RuntimeError("FeatureExtractor must be fitted before calling transform().")
        if raw_texts is None:
            raw_texts = processed_texts
        if not SKLEARN_OK:
            return self._structural_features(raw_texts)
        tfidf = self.vectorizer.transform(processed_texts).toarray()
        struct = np.clip(self.scaler.transform(self._structural_features(raw_texts)), 0.0, 1.0)
        return np.hstack([tfidf, struct])
