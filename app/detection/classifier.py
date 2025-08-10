# app/detection/classifier.py

import os
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

MODEL_PATH = "models/sensitive_data_model.pkl"

# Example labeled data for training the classifier
training_data = [
    ("My credit card number is 4111-1111-1111-1111", "sensitive"),
    ("Here is the API key: sk_live_abc123XYZ", "sensitive"),
    ("User login details: admin@example.com, Pass@123", "sensitive"),
    ("Lunch is at 1 PM today", "non-sensitive"),
    ("Team meeting at 3 PM", "non-sensitive"),
    ("Birthday celebration next week", "non-sensitive")
]

class SensitiveDataClassifier:
    def __init__(self):
        self.vectorizer = TfidfVectorizer()
        self.model = LogisticRegression()
        self.trained = False

    def train(self):
        texts, labels = zip(*training_data)
        X = self.vectorizer.fit_transform(texts)
        self.model.fit(X, labels)
        joblib.dump((self.vectorizer, self.model), MODEL_PATH)
        self.trained = True
        print("[*] Classifier trained and saved.")

    def load(self):
        if os.path.exists(MODEL_PATH):
            try:
                self.vectorizer, self.model = joblib.load(MODEL_PATH)
                self.trained = True
                print("[*] Classifier loaded from disk.")
            except Exception as e:
                print(f"[!] Failed to load model: {e} — Retraining...")
                self.train()
        else:
            self.train()

    def classify(self, text):
        if not self.trained:
            self.load()
        X = self.vectorizer.transform([text])
        return self.model.predict(X)[0]
