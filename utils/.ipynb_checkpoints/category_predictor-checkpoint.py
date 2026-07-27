import joblib
import os

# Load saved model
MODEL_PATH = os.path.join("models", "resume_classifier.pkl")
TFIDF_PATH = os.path.join("models", "tfidf.pkl")
ENCODER_PATH = os.path.join("models", "label_encoder.pkl")

model = joblib.load(MODEL_PATH)
tfidf = joblib.load(TFIDF_PATH)
encoder = joblib.load(ENCODER_PATH)


def predict_category(resume_text):
    """
    Predict resume category
    """

    vector = tfidf.transform([resume_text])

    prediction = model.predict(vector)

    category = encoder.inverse_transform(prediction)[0]

    return category