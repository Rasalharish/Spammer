import pickle
import string
import os

def clean_message(msg):
    """Cleans a message by lowercasing and removing punctuation."""
    msg = msg.lower()
    msg = msg.translate(str.maketrans('', '', string.punctuation))
    return msg

class SpamDetector:
    def __init__(self, model_path='model/spam_classifier.pkl'):
        """
        Initializes the SpamDetector by loading the trained model and vectorizer.
        """
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model file not found at {model_path}")

        with open(model_path, 'rb') as f:
            self.model, self.vectorizer = pickle.load(f)

    def predict(self, message):
        """
        Predicts whether a message is spam or ham.
        """
        cleaned_message = clean_message(message)
        vectorized_message = self.vectorizer.transform([cleaned_message])
        prediction = self.model.predict(vectorized_message)[0]
        return "Spam" if prediction == 1 else "Ham"
