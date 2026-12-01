"""
Intelligent Summarizer (Module 10 upgrade).
"""
import numpy as np
try:
    from sklearn.feature_extraction.text import TfidfVectorizer
    SKLEARN_OK = True
except ImportError:
    SKLEARN_OK = False

from src.data_processing.text_preprocessor import TextPreprocessor


class IntelligentSummarizer:
    def __init__(self):
        self.preprocessor = TextPreprocessor()

    def summarize_article(self, article_text: str, summary_type: str = "balanced"):
        sentences = self.preprocessor.get_sentences(article_text)
        if not sentences:
            return ""
        n_map = {"brief": 2, "balanced": 3, "detailed": 5}
        k = min(n_map.get(summary_type, 3), len(sentences))
        if len(sentences) <= k or not SKLEARN_OK:
            return " ".join(sentences[:k])
        vec = TfidfVectorizer(stop_words="english")
        try:
            mat = vec.fit_transform(sentences).toarray()
            scores = mat.sum(axis=1)
        except ValueError:
            return " ".join(sentences[:k])
        scores[0] *= 1.15
        top_idx = sorted(np.argsort(scores)[::-1][:k])
        return " ".join(sentences[i] for i in top_idx)
