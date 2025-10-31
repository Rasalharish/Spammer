# Description: This script trains a spam classifier model and saves it to a file.
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import pickle
import os
from spam_detector.detector import clean_message # Import the same cleaning function used in the app

# --- Constants ---
DATASET_URL = "https://raw.githubusercontent.com/justmarkham/pycon-2016-tutorial/master/data/sms.tsv"
MODEL_DIR = "model"
MODEL_PATH = os.path.join(MODEL_DIR, "spam_classifier.pkl")

# --- Main Script ---
def main():
    """
    Main function to train and save the spam classifier model.
    """
    print("--- Starting Model Generation ---")

    # --- 1. Load Dataset ---
    print(f"Loading dataset from {DATASET_URL}...")
    try:
        df = pd.read_csv(DATASET_URL, sep='	', header=None, names=['label', 'message'])
        print("Dataset loaded successfully.")
    except Exception as e:
        print(f"Error loading dataset: {e}")
        return

    # --- 2. Clean Messages ---
    print("Cleaning and preprocessing messages...")
    df['cleaned_message'] = df['message'].apply(clean_message)
    print("Messages cleaned successfully.")

    # --- 3. Feature Extraction (Vectorization) ---
    print("Vectorizing messages using TF-IDF...")
    vectorizer = TfidfVectorizer(max_features=5000)
    X = vectorizer.fit_transform(df['cleaned_message'])
    y = df['label'].apply(lambda x: 1 if x == 'spam' else 0)
    print("Vectorization complete.")

    # --- 4. Train Model ---
    print("Training the Multinomial Naive Bayes model...")
    model = MultinomialNB()
    model.fit(X, y)
    print("Model training complete.")

    # --- 5. Save Model and Vectorizer ---
    # Create model directory if it doesn't exist
    if not os.path.exists(MODEL_DIR):
        os.makedirs(MODEL_DIR)

    print(f"Saving model and vectorizer to {MODEL_PATH}...")
    try:
        with open(MODEL_PATH, 'wb') as f:
            pickle.dump((model, vectorizer), f)
        print(f"✅ Model saved successfully to {MODEL_PATH}")
    except Exception as e:
        print(f"Error saving model: {e}")

    print("--- Model Generation Complete ---")

if __name__ == '__main__':
    main()
