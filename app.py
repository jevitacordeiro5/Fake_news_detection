
from flask import Flask, render_template, request, jsonify
import joblib
import re
import string

app = Flask(__name__)

# Load trained ML model and TF-IDF vectorizer
model = joblib.load("fake_news_model.pkl")
tfidf = joblib.load("tfidf_vectorizer.pkl")


# Text preprocessing (same as model training)
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"<.*?>", "", text)
    text = re.sub(r"\d+", "", text)
    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )
    text = re.sub(r"\s+", " ", text).strip()
    return text


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:
        data = request.get_json()
        news = data.get("news", "").strip()

        if not news:
            return jsonify({
                "error": "Please enter a news article."
            }), 400

        # Clean input text
        cleaned_news = clean_text(news)

        # Convert text into TF-IDF features
        news_vector = tfidf.transform([cleaned_news])

        # Predict using Logistic Regression
        prediction = model.predict(news_vector)[0]
        probabilities = model.predict_proba(news_vector)[0]

        if prediction == 0:
            result = "Fake News"
            confidence = probabilities[0] * 100
        else:
            result = "Real News"
            confidence = probabilities[1] * 100

        return jsonify({
            "prediction": result,
            "confidence": round(float(confidence), 2)
        })

    except Exception as e:
        return jsonify({
            "error": "Prediction failed. Please try again."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
