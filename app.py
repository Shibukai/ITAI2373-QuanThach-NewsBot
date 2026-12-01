"""
Flask Web Application for NewsBot 2.0 (Bonus Feature: +30 points)
Built following the ITAI 2373 Web App Development Tutorial.
"""
from flask import Flask, render_template, request, jsonify, flash
from config.settings import FLASK_SECRET_KEY
from src.newsbot_system import NewsBot2System

app = Flask(__name__)
app.secret_key = FLASK_SECRET_KEY

newsbot = NewsBot2System()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze_text():
    text = request.form.get("text", "").strip()
    if not text:
        flash("Please enter some news text to analyze.", "error")
        return render_template("index.html")

    result = newsbot.analyze_article(text)
    if "error" in result:
        flash(result["error"], "error")
        return render_template("index.html")

    newsbot.index_corpus(newsbot.indexed_articles + [text])
    return render_template("results.html", result=result, original_text=text)


@app.route("/api/analyze", methods=["POST"])
def api_analyze():
    data = request.get_json(silent=True) or {}
    text = data.get("text", "").strip()
    if not text:
        return jsonify({"error": "No text provided"}), 400
    return jsonify(newsbot.analyze_article(text))


@app.route("/api/query", methods=["POST"])
def api_query():
    data = request.get_json(silent=True) or {}
    query = data.get("query", "").strip()
    if not query:
        return jsonify({"error": "No query provided"}), 400
    return jsonify(newsbot.ask(query))


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=5000)
