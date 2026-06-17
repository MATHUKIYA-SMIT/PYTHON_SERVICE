import re
import joblib
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS
from nltk.stem import PorterStemmer

# Load trained files
model = joblib.load("models/review_sentiment/sentiment_model.pkl")
vectorizer = joblib.load("models/review_sentiment/vectorizer.pkl")
label_encoder = joblib.load("models/review_sentiment/label_encoder.pkl")

ps = PorterStemmer()
stop_words = ENGLISH_STOP_WORDS
def clean_text(text):

    text = text.lower()
    text = re.sub(r"[^a-zA-Z]", " ", text)

    words = text.split()

    words = [
        ps.stem(word)
        for word in words
        if word not in stop_words
    ]

    return " ".join(words)

def predict_review_sentiment(review_text):

    cleaned_review = clean_text(review_text)
    review_vector = vectorizer.transform([cleaned_review])
    prediction = model.predict(review_vector)[0]
    sentiment = label_encoder.inverse_transform([prediction])[0]
    return sentiment