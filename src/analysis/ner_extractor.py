"""
Entity Relationship Mapper (Module 8 upgrade).
Uses spaCy when available with a capitalized-phrase fallback, plus co-occurrence graph edges.
"""
import re
from collections import defaultdict

try:
    import spacy
    SPACY_OK = True
except ImportError:
    SPACY_OK = False


class EntityRelationshipMapper:
    """Extracts named entities and builds co-occurrence relationship edges."""

    def __init__(self, model_name: str = "en_core_web_sm"):
        self.nlp = None
        if SPACY_OK:
            try:
                self.nlp = spacy.load(model_name)
            except OSError:
                self.nlp = None

    def extract_entities(self, article_text: str):
        if not article_text:
            return []
        if self.nlp is not None:
            doc = self.nlp(article_text)
            return [
                {"text": ent.text, "label": ent.label_}
                for ent in doc.ents
                if ent.label_ in {"PERSON", "ORG", "GPE", "MONEY", "DATE", "PRODUCT"}
            ]
        # Simple fallback: consecutive capitalized words not at sentence start
        candidates = re.findall(r"\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b", article_text)
        seen = []
        for c in candidates:
            if c not in seen and len(c) > 2:
                seen.append(c)
        return [{"text": c, "label": "ENTITY"} for c in seen[:15]]

    def build_knowledge_graph(self, articles):
        edges = defaultdict(int)
        for art in articles:
            ents = [e["text"] for e in self.extract_entities(art)]
            unique = sorted(set(ents))
            for i in range(len(unique)):
                for j in range(i + 1, len(unique)):
                    edges[(unique[i], unique[j])] += 1
        return [
            {"source": k[0], "target": k[1], "weight": v}
            for k, v in sorted(edges.items(), key=lambda x: x[1], reverse=True)
        ]
