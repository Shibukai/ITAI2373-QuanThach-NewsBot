# NewsBot Intelligence System 2.0 (ITAI 2373 Final Project)

**Author:** Quan Thach (Solo Submission)  
**Midterm Foundation:** [ITAI2373-QuanThach-NewsBot-Midterm](https://github.com/Shibukai/ITAI2373-QuanThach-NewsBot-Midterm-/tree/main)

## Overview
NewsBot 2.0 upgrades my midterm BBC News NLP pipeline (600 articles, 5 categories, MultinomialNB 94.17% test accuracy) into a modular Python package and Flask web app with four integrated modules:
- **Module A (Advanced Content Analysis):** Ensemble classification with confidence scores, LDA/NMF topic modeling, VADER sentiment tracking, and spaCy NER.
- **Module B (Language Understanding & Generation):** Extractive summarization, TF-IDF semantic search, and a bias/sensationalism signal check (bonus research extension).
- **Module C (Multilingual Intelligence):** Language detection and translation wrapper (`deep-translator` with offline fallback).
- **Module D (Conversational Interface):** Intent classification and filter extraction for natural-language queries.
- **Bonus Web App:** Flask interface (`app.py`) with `/`, `/analyze`, `/api/analyze`, and `/api/query`.

## Quick Setup
```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
pytest tests/
python app.py
```

## Individual Contributions & Attribution
Completed solo by Quan Thach. External libraries (`scikit-learn`, `nltk`, `spacy`, `flask`, `deep-translator`, `langdetect`) and AI coding assistance were used for refactoring and boilerplate structure.
