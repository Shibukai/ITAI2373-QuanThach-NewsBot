"""
Configuration settings for NewsBot 2.0 (ITAI 2373 Final Project)
Author: Quan Thach
"""
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
MODELS_DIR = DATA_DIR / "models"
RESULTS_DIR = DATA_DIR / "results"

# Midterm baseline parameters carried over
TFIDF_MAX_FEATURES = 5000
TFIDF_NGRAM_RANGE = (1, 2)
TFIDF_MIN_DF = 2
TFIDF_MAX_DF = 0.8
RANDOM_STATE = 42
TEST_SIZE = 0.2

# NewsBot 2.0 settings
DEFAULT_N_TOPICS = 5
SUPPORTED_LANGUAGES = ["en", "es", "fr", "de", "vi"]
NEWS_CATEGORIES = ["business", "entertainment", "politics", "sport", "tech"]

FLASK_SECRET_KEY = os.environ.get("FLASK_SECRET_KEY", "dev-secret-key-itai2373")
