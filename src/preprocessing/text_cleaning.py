"""
Text Cleaning Module
This module contains functions for cleaning and preprocessing text data from URLs.
"""

import re
from typing import List

def clean_url(url: str) -> str:
    """
    Clean and normalize URL text.
    
    Args:
        url: Raw URL string
        
    Returns:
        Cleaned URL string
    """
    # Remove protocol
    url = re.sub(r'https?://', '', url)
    # Remove trailing slashes
    url = url.rstrip('/')
    return url

def tokenize(text: str) -> List[str]:
    """
    Tokenize text into words.
    
    Args:
        text: Text to tokenize
        
    Returns:
        List of tokens
    """
    return text.lower().split()

def remove_special_chars(text: str) -> str:
    """
    Remove special characters from text.
    
    Args:
        text: Input text
        
    Returns:
        Text with special characters removed
    """
    return re.sub(r'[^a-zA-Z0-9\s]', '', text)

if __name__ == "__main__":
    test_url = "https://example-phishing.com/page"
    print(f"Original: {test_url}")
    print(f"Cleaned: {clean_url(test_url)}")
