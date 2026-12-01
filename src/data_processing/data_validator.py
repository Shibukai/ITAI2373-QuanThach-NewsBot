"""
Data validation utilities to catch empty, duplicate, or malformed news records.
"""


class DataValidator:
    """Runs basic quality checks on incoming articles or DataFrames."""

    def __init__(self, min_chars: int = 20):
        self.min_chars = min_chars

    def validate_article(self, text: str):
        if not isinstance(text, str) or not text.strip():
            return False, "Article text is empty."
        if len(text.strip()) < self.min_chars:
            return False, f"Article is too short (minimum {self.min_chars} characters)."
        return True, "OK"

    def validate_batch(self, articles):
        valid = []
        issues = []
        seen = set()
        for idx, art in enumerate(articles):
            ok, msg = self.validate_article(art)
            if not ok:
                issues.append({"index": idx, "reason": msg})
                continue
            norm = art.strip().lower()
            if norm in seen:
                issues.append({"index": idx, "reason": "Duplicate article."})
                continue
            seen.add(norm)
            valid.append(art.strip())
        return valid, issues
