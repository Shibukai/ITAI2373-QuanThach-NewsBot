# 🤖 NewsBot Intelligence System 2.0

## ITAI 2373 — Final Capstone Project

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Web%20Application-000000?logo=flask)](https://flask.palletsprojects.com/)
[![spaCy](https://img.shields.io/badge/spaCy-NLP-09A3D5)](https://spacy.io/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-Machine%20Learning-F7931E?logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![License](https://img.shields.io/badge/License-Educational-lightgrey)](#)

> A modular, production-ready news intelligence platform that transforms raw news articles into classified, summarized, searchable, and conversational insights.

---

## 📋 Project Overview

This capstone project upgrades my midterm NewsBot NLP pipeline into a comprehensive news intelligence platform. Building on the original BBC News foundation, NewsBot 2.0 organizes ingestion, preprocessing, analysis, language understanding, multilingual translation, and conversational querying into a modular system.

### 📊 Dataset

| Detail | Information |
|---|---|
| **Source** | Kaggle Learn AI BBC News Dataset |
| **Total Records** | 600 clean articles |
| **Categories** | Business, Entertainment, Politics, Sports, Technology |
| **Distribution** | 120 articles per category |
| **Data Split** | 480 training / 120 testing |

---

## ✨ System Features

| Module | Feature |
|---|---|
| **1. Ingestion** | Automated Kaggle dataset loading and data validation |
| **2. Preprocessing** | HTML, URL, email, punctuation, and text cleaning |
| **3. Feature Extraction** | TF-IDF, VADER sentiment, and article-length features |
| **4. Linguistic Analysis** | spaCy-based named entity recognition |
| **5. Syntax Analysis** | POS and dependency-oriented linguistic processing |
| **6. Sentiment Tracking** | VADER scores, temporal trends, and z-score anomalies |
| **7. Classification** | Multinomial Naive Bayes and Logistic Regression soft-voting ensemble |
| **8. Entity Mapping** | Co-occurrence entity relationships and graph edges |
| **9. Topic Modeling** | LDA and NMF discovery with trend tracking |
| **10. Language Understanding** | Extractive summaries, n-gram search, and bias/sensationalism checks |
| **11. Multilingual Intelligence** | Language detection, translation, and cross-lingual analysis |
| **12. Conversation** | Intent classification, query processing, and generated responses |
| **Bonus** | Flask web interface with HTML and JSON APIs |

---

## 🙋‍♂️ Individual Contributions

Since this project was completed individually, I handled the full refactoring, module design, testing, and web integration.

- **Ingestion and Automation:** Configured Kaggle API access and added validation for empty or duplicate articles.
- **Text Preprocessing:** Refactored regular-expression cleaning and NLTK lemmatization into a reusable `TextPreprocessor`.
- **Feature Extraction and Classification:** Expanded the midterm 94.17% Multinomial Naive Bayes baseline into a soft-voting ensemble using Multinomial Naive Bayes and Logistic Regression.
- **Linguistic and Entity Analysis:** Added entity relationship mapping with co-occurrence graph edges, expanding on the midterm spaCy extraction pipeline.
- **Sentiment and Anomaly Detection:** Added temporal sentiment tracking and z-score anomaly detection.
- **Topic Modeling:** Implemented LDA and NMF discovery with date-based trend tracking.
- **Language Understanding:** Built brief, balanced, and detailed extractive summarization, n-gram semantic search, and content signal analysis.
- **Multilingual Intelligence:** Added language detection and translation routing for non-English articles.
- **Conversational Interface:** Created intent classification, query processing, and natural-language response generation.
- **Web Interface:** Built a Flask application with analysis and conversational API routes.

---

## 🛠️ Repository Structure

```text
ITAI2373-QuanThach-NewsBot/
├── README.md
├── requirements.txt
├── app.py
├── config/
│   ├── settings.py
│   └── api_keys_template.txt
├── src/
│   ├── newsbot_system.py
│   ├── data_processing/
│   ├── analysis/
│   ├── language_models/
│   ├── multilingual/
│   ├── conversation/
│   └── utils/
├── notebooks/
├── tests/
├── templates/
├── static/
├── docs/
├── data/
│   └── raw/
└── reports/
```

🚀 Quick Start
1. Install Dependencies
bash
pip install -r requirements.txt
2. Download the spaCy Language Model
bash
python -m spacy download en_core_web_sm
3. Run the Test Suite
bash
python -m unittest discover -s tests -v
4. Launch the Web Application
bash
python app.py
The application will then be available through the local Flask server.

🌐 Web Application Routes
Route	Method	Description
/	GET	Main web interface
/analyze	GET/POST	Article analysis page
/api/analyze	POST	Programmatic article analysis
/api/query	POST	Natural-language news queries
Example Query
“Show me positive technology news about Apple.”

🎥 Video Demonstration
A walkthrough covering the core NLP pipeline and live system demonstration:

[Watch the Project Video](https://www.youtube.com/watch?v=OmQSEeGae98&feature=youtu.be)

🧰 Technology Stack
Python
Flask
scikit-learn
NLTK
spaCy
VADER Sentiment
LDA and NMF
langdetect
deep-translator
📚 Attribution
Author: Quan Thach
Course: ITAI 2373
Project: NewsBot Intelligence System 2.0

Built using scikit-learn, NLTK, spaCy, Flask, langdetect, and deep-translator, with AI coding assistance used for refactoring and documentation structure.
