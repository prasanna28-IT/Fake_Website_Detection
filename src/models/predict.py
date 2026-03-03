"""
Prediction Module
This module handles predictions using the trained model.
"""

import pickle
from typing import Dict

def load_model(filepath: str):
    """Load trained model from file."""
    with open(filepath, 'rb') as f:
        return pickle.load(f)

def load_vectorizer(filepath: str):
    """Load trained vectorizer from file."""
    with open(filepath, 'rb') as f:
        return pickle.load(f)

def predict(model, features):
    """
    Make prediction using the model.
    
    Args:
        model: Trained model
        features: Feature vector for prediction
        
    Returns:
        Prediction and confidence
    """
    prediction = model.predict([features])
    probability = model.predict_proba([features])
    
    result = {
        'prediction': int(prediction[0]),
        'label': 'Phishing' if prediction[0] == 1 else 'Legitimate',
        'confidence': float(max(probability[0]))
    }
    return result

def batch_predict(model, features_list):
    """Make predictions for multiple samples."""
    predictions = model.predict(features_list)
    probabilities = model.predict_proba(features_list)
    
    results = []
    for pred, prob in zip(predictions, probabilities):
        results.append({
            'prediction': int(pred),
            'label': 'Phishing' if pred == 1 else 'Legitimate',
            'confidence': float(max(prob))
        })
    return results

if __name__ == "__main__":
    print("Prediction module loaded successfully")
    print("Use predict() for single predictions")
    print("Use batch_predict() for multiple predictions")
