"""
URL Feature Extraction Module
This module extracts features from URLs for machine learning models.
"""

from typing import Dict
import re

def extract_url_features(url: str) -> Dict[str, float]:
    """
    Extract features from a URL.
    
    Args:
        url: The URL to extract features from
        
    Returns:
        Dictionary of features
    """
    features = {
        'domain_length': len(get_domain(url)),
        'special_char_count': count_special_chars(url),
        'dot_count': url.count('.'),
        'dash_count': url.count('-'),
        'has_https': 1 if url.startswith('https') else 0,
        'has_suspicious_keywords': check_suspicious_keywords(url),
        'subdomain_count': url.count('.'),
    }
    return features

def get_domain(url: str) -> str:
    """Extract domain from URL."""
    url = re.sub(r'https?://', '', url)
    return url.split('/')[0]

def count_special_chars(url: str) -> int:
    """Count special characters in URL."""
    return len(re.findall(r'[^a-zA-Z0-9/.:_\-]', url))

def check_suspicious_keywords(url: str) -> int:
    """Check for suspicious keywords in URL."""
    suspicious = ['verify', 'confirm', 'update', 'urgent', 'secure', 'click']
    return 1 if any(keyword in url.lower() for keyword in suspicious) else 0

if __name__ == "__main__":
    test_url = "https://example-verify.com"
    features = extract_url_features(test_url)
    print(f"Features for {test_url}:")
    for key, value in features.items():
        print(f"  {key}: {value}")
