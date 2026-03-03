"""
Model Training Module
This module trains the machine learning model for fake website detection.
"""

import pickle
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer

def load_data(filepath: str):
    """Load training data from CSV."""
    return pd.read_csv(filepath)

def prepare_features(df):
    """Prepare feature matrix from dataframe."""
    X = df.drop('label', axis=1)
    y = df['label']
    return X, y

def train_model(X_train, y_train):
    """Train the Random Forest model."""
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    return model

def train_vectorizer(texts):
    """Train TF-IDF vectorizer."""
    vectorizer = TfidfVectorizer(max_features=100, ngram_range=(1, 2))
    vectorizer.fit(texts)
    return vectorizer

def save_model(model, filepath: str):
    """Save trained model to file."""
    with open(filepath, 'wb') as f:
        pickle.dump(model, f)
    print(f"Model saved to {filepath}")

if __name__ == "__main__":
    print("Training module loaded successfully")
    print("Use train_model() to train the classifier")
    print("Use save_model() to save trained models")
