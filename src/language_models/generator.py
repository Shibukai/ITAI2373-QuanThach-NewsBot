"""
Content Enhancement & Research Extension Module (Bias / Sensationalism Check + Insights).
"""
import re


class ContentEnhancer:
    """Generates structured insights and runs a basic bias/sensationalism check (bonus extension)."""

    SENSATIONAL_WORDS = {
        "shocking", "unbelievable", "disaster", "miracle", "outrageous",
        "slams", "destroys", "catastrophic", "explosive", "secret"
    }

    def detect_bias_signals(self, article_text: str):
        words = re.findall(r"[a-zA-Z]+", (article_text or "").lower())
        hits = sorted({w for w in words if w in self.SENSATIONAL_WORDS})
        exclamations = (article_text or "").count("!")
        score = min(1.0, (len(hits) * 0.2) + (exclamations * 0.1))
        level = "Low" if score < 0.25 else ("Moderate" if score < 0.6 else "High")
        return {
            "bias_risk": level,
            "signal_score": round(score, 2),
            "flagged_terms": hits,
        }

    def enhance_article(self, analysis_result: dict):
        cat = analysis_result.get("classification", {}).get("category", "general")
        sent = analysis_result.get("sentiment", {}).get("label", "Neutral")
        ents = analysis_result.get("entities", [])
        ent_names = ", ".join(e["text"] for e in ents[:4]) if ents else "none detected"
        return {
            "executive_takeaway": f"Classified as {cat} with {sent.lower()} tone; key entities: {ent_names}.",
            "bias_check": analysis_result.get("bias_check", {}),
        }
