# How to Run the Fake Website Detection System

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Windows/macOS/Linux

---

## 🚀 Step 1: Install Dependencies

Navigate to the project directory and install required packages:

```bash
cd "c:\Users\tpras\OneDrive\Desktop\Fake Website Detection Using NLP"

pip install -r requirements.txt
```

**Packages installed:**
- Flask 3.1.3 (Web framework)
- scikit-learn 1.8.0 (Machine learning)
- pandas 3.0.1 (Data processing)
- numpy 2.4.2 (Numerical computing)

---

## 🎯 Step 2: Run the Application

### Option A: Using Python Directly (Recommended)

```bash
python src/app/app.py
```

### Option B: Using Full Python Path (If above doesn't work)

```bash
C:\Users\tpras\AppData\Local\Programs\Python\Python313\python.exe src/app/app.py
```

**Expected Output:**
```
============================================================
🔍 FAKE WEBSITE DETECTION SYSTEM
============================================================
📍 Server running on: http://localhost:5000
📊 API Health Check: http://localhost:5000/api/health
✅ Press CTRL+C to stop the server
============================================================

 * Debugger is active!
 * Debugger PIN: 393-245-425
```

---

## 🌐 Step 3: Access the Web Interface

Once the server is running, open your browser and navigate to:

**http://localhost:5000**

---

## 📡 API Endpoints

### 1. **Web Interface**
- **URL:** `http://localhost:5000/`
- **Method:** GET
- **Description:** Interactive web UI for URL checking

### 2. **URL Checking Endpoint**
- **URL:** `http://localhost:5000/check`
- **Method:** POST
- **Content-Type:** application/json

**Request Example:**
```json
{
  "url": "https://confirm-password.biz"
}
```

**Response Example (Legitimate URL):**
```json
{
  "confidence": 0.25,
  "features": {
    "dash_count": 1,
    "domain_length": 20,
    "dot_count": 1,
    "has_https": 1,
    "has_suspicious_keywords": 1,
    "special_char_count": 0,
    "subdomain_count": 1
  },
  "message": "✓ This URL appears to be safe.",
  "prediction": "Legitimate",
  "suspicion_score": 3,
  "url": "https://confirm-password.biz"
}
```

**Response Example (Phishing URL):**
```json
{
  "confidence": 0.58,
  "features": {...},
  "message": "⚠️ Warning: This URL shows 7/12 phishing indicators.",
  "prediction": "Phishing",
  "suspicion_score": 7,
  "url": "https://payp@l-verify-account.com"
}
```

### 3. **Health Check Endpoint**
- **URL:** `http://localhost:5000/api/health`
- **Method:** GET
- **Response:** `{"status": "healthy"}`

---

## 🧪 Testing the Application

### Test 1: Using the Web Interface
1. Open http://localhost:5000
2. Enter a URL: `https://google.com`
3. Click "Check URL"
4. View results with confidence score and features

### Test 2: Using PowerShell (Command Line)

**Test a legitimate URL:**
```powershell
$body = '{"url": "https://google.com"}'
Invoke-WebRequest -Uri "http://localhost:5000/check" -Method POST -Headers @{'Content-Type'='application/json'} -Body $body -UseBasicParsing | Select-Object -ExpandProperty Content
```

**Test a suspicious URL:**
```powershell
$body = '{"url": "https://payp@l-verify-account.com"}'
Invoke-WebRequest -Uri "http://localhost:5000/check" -Method POST -Headers @{'Content-Type'='application/json'} -Body $body -UseBasicParsing | Select-Object -ExpandProperty Content
```

### Test 3: Using Python

```python
import sys
sys.path.insert(0, r'c:\Users\tpras\OneDrive\Desktop\Fake Website Detection Using NLP')

from src.feature_extraction.url_features import extract_url_features
from src.preprocessing.text_cleaning import clean_url

# Test URL cleaning
url = "https://example-phishing.com/page"
print(f"Original: {url}")
print(f"Cleaned: {clean_url(url)}")

# Test feature extraction
features = extract_url_features("https://suspicious-site.com")
print("\nExtracted Features:")
for key, value in features.items():
    print(f"  {key}: {value}")
```

---

## 🔍 How the Detection Works

The system analyzes URLs using a heuristic scoring system based on these features:

| Feature | Phishing Score |
|---------|---|
| Domain length > 20 chars | +2 |
| Special characters > 2 | +3 |
| Multiple dashes (>2) | +2 |
| Suspicious keywords | +3 |
| HTTP (not HTTPS) | +1 |

**Final Score Interpretation:**
- **0-4:** Legitimate (Green)
- **5+:** Phishing (Red)

**Suspicious Keywords:** verify, confirm, update, urgent, secure, click

---

## 📂 Project Structure

```
Fake Website Detection Using NLP/
├── data/
│   └── dataset.csv                 # Sample training data
├── src/
│   ├── preprocessing/
│   │   └── text_cleaning.py       # URL text cleaning
│   ├── feature_extraction/
│   │   └── url_features.py        # Feature extraction logic
│   ├── models/
│   │   ├── train.py               # Model training
│   │   └── predict.py             # Prediction module
│   └── app/
│       ├── app.py                 # Flask web server
│       └── templates/
│           └── index.html         # Web interface
├── models/
│   ├── model.pkl                  # Trained model
│   └── vectorizer.pkl             # TF-IDF vectorizer
├── requirements.txt               # Python dependencies
├── README.md                      # Project documentation
└── HOW_TO_RUN.md                 # This file
```

---

## 🛑 How to Stop the Server

Press **CTRL+C** in the terminal running the Flask app.

---

## 🔧 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'flask'"

**Solution:**
```bash
pip install flask scikit-learn pandas numpy
```

### Issue: "Port 5000 is already in use"

**Solution:** Kill the process using port 5000:
```powershell
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### Issue: Template not found error

**Solution:** Ensure you're running the app from the correct directory:
```bash
cd "c:\Users\tpras\OneDrive\Desktop\Fake Website Detection Using NLP"
python src/app/app.py
```

---

## 📊 Sample URLs to Test

### Legitimate URLs:
- https://google.com
- https://github.com
- https://stackoverflow.com

### Suspicious URLs:
- https://payp@l-verify.com
- https://confirm-account-details.biz
- https://update-windows-urgent.com
- https://click-here-now-verify.xyz

---

## ✨ Features

✅ Real-time URL analysis
✅ Feature extraction (domain length, special chars, etc.)
✅ Confidence scoring
✅ Detailed results with explanations
✅ Responsive web interface
✅ RESTful API
✅ Health check endpoint

---

## 📝 Notes

- The system uses heuristic analysis, not a machine learning model
- For production use, implement a trained RandomForest model
- Integrate with threat intelligence APIs for better accuracy
- Consider using YARA rules for signature-based detection

---

**Created:** March 3, 2026
**Status:** ✅ All tests passing
