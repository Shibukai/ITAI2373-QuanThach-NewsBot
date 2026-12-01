🤖 NewsBot Intelligence System 2.0 (ITAI 2373 Final Project)

📋 Project Overview

This capstone project upgrades my midterm NewsBot NLP pipeline into a modular, production-ready news intelligence platform. Building on the original BBC News foundation, NewsBot 2.0 integrates advanced topic modeling, extractive summarization, semantic search, multilingual detection and translation, a conversational query interface, and a bonus Flask web application.

Dataset Source: Kaggle Learn AI BBC News Dataset

Total Records: 600 clean articles sampled evenly (120 per category) to optimize execution speed (480 train / 120 test).

Core Categories: Business, Entertainment, Politics, Sports, and Technology.

🙋‍♂️ Individual Project Contributions

Since I executed this project individually (Solo), I handled the entire refactoring, module design, testing, and web integration from my midterm baseline:

Ingestion & Automation (Module 1): Carried over the automated dataset configuration (os.environ['KAGGLE_API_TOKEN']) and added DataValidator checks for empty or duplicate articles.

Text Preprocessing (Module 2): Refactored my midterm regex filters (HTML tags, URLs, emails, punctuation) and NLTK lemmatization into TextPreprocessor.

Feature Extraction & Classification (Modules 3 & 7): Built on my midterm 94.17% MultinomialNB baseline (5,000 TF-IDF + VADER + length features) by adding a soft-voting ensemble (MultinomialNB + LogisticRegression) with confidence scores and top TF-IDF keyword explanations.

Linguistic, Syntax & Entities (Modules 4, 5 & 8): Upgraded spaCy NER extraction (which pulled 17,763 entities in the midterm) into EntityRelationshipMapper with co-occurrence graph edges.

Sentiment & Anomaly Tracking (Module 6): Extended VADER sentiment scoring with temporal tracking and z-score anomaly detection.

Topic Modeling & Discovery (Module 9): Implemented LDA and NMF topic discovery (TopicDiscoveryEngine) with date-based trend tracking.

Language Understanding & Generation (Module 10): Added TF-IDF extractive summarization (brief, balanced, detailed), n-gram cosine semantic search, and a bonus sensationalism/bias signal checker.

Multilingual Intelligence (Module 11): Built LanguageDetector (langdetect + stopword fallback) and TranslatorService (deep-translator + offline fallback) to route non-English articles through the pipeline.

Conversational Interface (Module 12): Created IntentClassifier, QueryProcessor, and ResponseGenerator to handle natural-language queries like "Show me positive tech news about Apple".

Web Application Frontend (Bonus): Built a Flask web app (app.py, templates/, static/) with /, /analyze, /api/analyze, and /api/query routes.

🛠️ Repository Structure

ITAI2373-QuanThach-NewsBot/ (Final Branch)
├── README.md
├── requirements.txt
├── app.py                              # Bonus Flask web application
├── config/
│   ├── settings.py
│   └── api_keys_template.txt
├── src/
│   ├── newsbot_system.py               # Unified NewsBot2System orchestrator
│   ├── data_processing/                # TextPreprocessor, FeatureExtractor, DataValidator
│   ├── analysis/                       # Classifier, TopicModeler, Sentiment, NER
│   ├── language_models/                # Summarizer, SemanticSearch, Bias/ContentEnhancer
│   ├── multilingual/                   # LanguageDetector, Translator, CrossLingualAnalyzer
│   ├── conversation/                   # IntentClassifier, QueryProcessor, ResponseGenerator
│   └── utils/                          # Visualization, Evaluation, Export
├── notebooks/                          # 01_Data_Exploration.ipynb .. 07_System_Integration.ipynb
├── tests/                              # Unit & integration tests (4/4 passing)
├── templates/ & static/                # Flask HTML views, CSS, and JS
├── docs/                               # Markdown guides & API reference
├── data/raw/                           # Dataset archive (learn-ai-bbc.zip)
└── reports/                            # Technical Doc, Exec Summary, Reflective Journal, PPTX


🚀 Quick Setup

pip install -r requirements.txt
python -m spacy download en_core_web_sm
python -m unittest discover -s tests -v
python app.py


🎥 Video Demonstration

Walkthrough video from the midterm foundation covering the core NLP pipeline and live system demo:

Video Demonstration Link: https://youtu.be/OmQSEeGae98

📚 Attribution

Solo project by Quan Thach (ITAI 2373). Built using scikit-learn, nltk, spacy, flask, langdetect, and deep-translator, with AI coding assistance used for refactoring and documentation structure.
