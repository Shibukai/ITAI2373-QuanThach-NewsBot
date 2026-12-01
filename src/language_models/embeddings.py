"""
Semantic Search Engine using TF-IDF cosine similarity (with word-overlap fallback).
"""
import numpy as np
try:
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity
    SKLEARN_OK = True
except ImportError:
    SKLEARN_OK = False


class SemanticSearchEngine:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2)) if SKLEARN_OK else None
        self.documents = []
        self.matrix = None

    def index_documents(self, documents):
        self.documents = list(documents)
        if self.documents and SKLEARN_OK:
            self.matrix = self.vectorizer.fit_transform(self.documents)
        return self

    def search(self, query: str, top_k: int = 3):
        if not self.documents:
            return []
        if not SKLEARN_OK or self.matrix is None:
            q_words = set(query.lower().split())
            scored = []
            for idx, doc in enumerate(self.documents):
                d_words = set(doc.lower().split())
                score = len(q_words & d_words) / max(len(q_words | d_words), 1)
                if score > 0:
                    scored.append({"index": idx, "score": round(score, 4), "text": doc})
            return sorted(scored, key=lambda x: x["score"], reverse=True)[:top_k]
        q_vec = self.vectorizer.transform([query])
        sims = cosine_similarity(q_vec, self.matrix)[0]
        ranked = np.argsort(sims)[::-1][:top_k]
        return [{"index": int(i), "score": round(float(sims[i]), 4), "text": self.documents[i]} for i in ranked if sims[i] > 0]
