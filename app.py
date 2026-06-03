from flask import Flask, render_template, request, jsonify
import os
os.environ["TRANSFORMERS_NO_TF"] = "1"
os.environ["USE_TF"] = "0"
from transformers import pipeline

app = Flask(__name__)

print("Loading summarization model... (first run downloads ~1.6GB)")
summarizer = pipeline(
    "summarization",
    model="sshleifer/distilbart-cnn-6-6"
)

print("Model loaded!")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/summarize", methods=["POST"])
def summarize():
    data = request.get_json()
    text = data.get("text", "").strip()

    if not text:
        return jsonify({"error": "No text provided"}), 400

    if len(text.split()) < 30:
        return jsonify({"error": "Text too short. Please enter at least 30 words."}), 400

    try:
        max_len = min(150, max(50, len(text.split()) // 3))
        result = summarizer(
            text,
            max_length=max_len,
            min_length=30,
            do_sample=False
        )
        summary = result[0]["summary_text"]
        word_count_original = len(text.split())
        word_count_summary = len(summary.split())
        compression = round((1 - word_count_summary / word_count_original) * 100)

        return jsonify({
            "summary": summary,
            "original_words": word_count_original,
            "summary_words": word_count_summary,
            "compression": compression
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)