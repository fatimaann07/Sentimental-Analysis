import os
import joblib

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

MODEL_PATH = os.path.join(
    BASE_DIR,
    "model",
    "sentiment_model.pkl"
)


def load_model():

    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            "Model not found. Train the model first."
        )

    return joblib.load(MODEL_PATH)


def predict_sentiment(text):

    model = load_model()

    prediction = model.predict([text])[0]

    probabilities = model.predict_proba([text])[0]

    confidence = max(probabilities) * 100

    return prediction, confidence