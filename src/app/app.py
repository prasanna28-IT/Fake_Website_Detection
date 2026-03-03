"""
Fake Website Detection Flask Application
Main application module for the web interface.
"""

from flask import Flask, render_template, request, jsonify
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))

from src.feature_extraction.url_features import extract_url_features
from src.preprocessing.text_cleaning import clean_url

app = Flask(__name__)

def analyze_url(url):
    """
    Analyze a URL and determine if it's phishing or legitimate.
    Uses heuristics based on URL features.
    """
    try:
        features = extract_url_features(url)
        
        # Heuristic scoring based on suspicious indicators
        suspicion_score = 0
        
        # High domain length suggests phishing
        if features['domain_length'] > 20:
            suspicion_score += 2
            
        # Special characters in domain are suspicious
        if features['special_char_count'] > 2:
            suspicion_score += 3
            
        # Multiple dashes suggest phishing
        if features['dash_count'] > 2:
            suspicion_score += 2
            
        # Suspicious keywords increase score
        if features['has_suspicious_keywords']:
            suspicion_score += 3
            
        # HTTP protocol is less secure than HTTPS
        if features['has_https'] == 0:
            suspicion_score += 1
        
        # Calculate confidence and prediction
        max_score = 12  # Maximum possible suspicion score
        confidence = min(suspicion_score / max_score, 1.0)
        
        if suspicion_score >= 5:
            prediction = 'Phishing'
            message = f'⚠️ Warning: This URL shows {suspicion_score}/12 phishing indicators.'
        else:
            prediction = 'Legitimate'
            message = '✓ This URL appears to be safe.'
        
        return {
            'prediction': prediction,
            'confidence': round(confidence, 2),
            'message': message,
            'suspicion_score': suspicion_score,
            'features': features
        }
    except Exception as e:
        return {
            'prediction': 'Error',
            'confidence': 0,
            'message': f'Error analyzing URL: {str(e)}',
            'error': str(e)
        }

@app.route('/')
def index():
    """Render the main page."""
    return render_template('index.html')

@app.route('/check', methods=['POST'])
def check_url():
    """
    Check if a URL is fake/phishing.
    Expected JSON: {"url": "https://example.com"}
    """
    try:
        data = request.get_json()
        url = data.get('url', '').strip()
        
        if not url:
            return jsonify({'error': 'URL is required'}), 400
        
        # Ensure URL has a protocol
        if not url.startswith('http://') and not url.startswith('https://'):
            url = 'https://' + url
        
        # Analyze the URL
        analysis_result = analyze_url(url)
        
        # Add the URL to result
        analysis_result['url'] = url
        
        return jsonify(analysis_result), 200
        
    except Exception as e:
        return jsonify({'error': str(e), 'status': 'error'}), 500

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({'status': 'healthy', 'message': 'Fake Website Detection API is running'}), 200

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🔍 FAKE WEBSITE DETECTION SYSTEM")
    print("="*60)
    print("📍 Server running on: http://localhost:5000")
    print("📊 API Health Check: http://localhost:5000/api/health")
    print("✅ Press CTRL+C to stop the server")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
