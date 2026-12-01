"""
Text preprocessing module upgraded from the ITAI 2373 Midterm NewsBot.
Includes regex cleaning, tokenization, stopword removal, and lemmatization.
"""
import re
import logging

logger = logging.getLogger(__name__)

try:
    import nltk
    from nltk.corpus import stopwords
    from nltk.tokenize import word_tokenize, sent_tokenize
    from nltk.stem import WordNetLemmatizer
    NLTK_AVAILABLE = True
except ImportError:
    NLTK_AVAILABLE = False

BASIC_STOPWORDS = {
    "the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for",
    "of", "with", "by", "from", "is", "are", "was", "were", "be", "been",
    "this", "that", "it", "as", "its", "they", "their", "he", "she", "we"
}


class TextPreprocessor:
    """Cleans and normalizes raw news text for downstream NLP modules."""

    def __init__(self, min_token_len: int = 3):
        self.min_token_len = min_token_len
        self.lemmatizer = None
        self.stop_words = set(BASIC_STOPWORDS)
        if NLTK_AVAILABLE:
            try:
                self.stop_words = set(stopwords.words("english"))
                self.lemmatizer = WordNetLemmatizer()
            except LookupError:
                logger.warning("NLTK corpora not downloaded; using basic fallback stopwords.")

    def clean_text(self, text: str) -> str:
        """Remove HTML, URLs, emails, and non-letter characters (from midterm)."""
        if text is None or not isinstance(text, str):
            if text is None:
                return ""
            text = str(text)
        text = text.lower()
        text = re.sub(r"<[^>]+>", " ", text)
        text = re.sub(r"http\S+|www\S+|https\S+", " ", text, flags=re.MULTILINE)
        text = re.sub(r"\S+@\S+", " ", text)
        text = re.sub(r"[^a-zA-Z\s]", " ", text)
        text = re.sub(r"\s+", " ", text).strip()
        return text

    def tokenize(self, text: str):
        """Tokenize text using NLTK if available, otherwise regex split."""
        if NLTK_AVAILABLE:
            try:
                return word_tokenize(text)
            except LookupError:
                pass
        return re.findall(r"[a-zA-Z]+", text)

    def preprocess_text(self, text: str) -> str:
        """Full normalization pipeline: clean -> tokenize -> stopwords -> lemmatize."""
        cleaned = self.clean_text(text)
        if not cleaned:
            return ""
        tokens = self.tokenize(cleaned)
        processed = []
        for tok in tokens:
            if tok in self.stop_words or len(tok) < self.min_token_len:
                continue
            if self.lemmatizer is not None:
                try:
                    tok = self.lemmatizer.lemmatize(tok)
                except LookupError:
                    pass
            processed.append(tok)
        return " ".join(processed)

    def get_sentences(self, text: str):
        """Split raw text into sentences for summarization and sentiment tracking."""
        if not text:
            return []
        if NLTK_AVAILABLE:
            try:
                return sent_tokenize(text)
            except LookupError:
                pass
        return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]
