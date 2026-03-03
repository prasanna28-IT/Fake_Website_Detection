# QUICK START - Fake Website Detection System

## 🎯 In 3 Steps

### Step 1: Install Dependencies
```bash
pip install flask scikit-learn pandas numpy
```

### Step 2: Start the Server
```bash
cd "c:\Users\tpras\OneDrive\Desktop\Fake Website Detection Using NLP"
python src/app/app.py
```

### Step 3: Open in Browser
Go to: **http://localhost:5000**

---

## 🧪 Quick Test Examples

### Test Legitimate URL
Enter in web UI: `https://google.com`
Result: **✓ Legitimate** (Green)

### Test Phishing URL
Enter in web UI: `https://payp@l-verify.com`
Result: **⚠️ Phishing** (Red)

---

## 📡 API Testing (PowerShell)

**Check a URL:**
```powershell
$body = '{"url": "https://google.com"}'
Invoke-WebRequest -Uri "http://localhost:5000/check" -Method POST `
  -Headers @{'Content-Type'='application/json'} -Body $body -UseBasicParsing `
  | Select-Object -ExpandProperty Content
```

**Health Check:**
```powershell
Invoke-WebRequest -Uri "http://localhost:5000/api/health" -UseBasicParsing `
  | Select-Object -ExpandProperty Content
```

---

## 📊 Detection Rules

| Score | Result | Example |
|-------|--------|---------|
| 0-4 | ✅ Legitimate | google.com |
| 5+ | ⚠️ Phishing | payp@l-verify.com |

### What Makes a URL Suspicious?
- Special characters (@, #, etc.) → **+3 points**
- Long domain (>20 chars) → **+2 points**
- Suspicious keywords (verify, confirm, update) → **+3 points**
- Multiple dashes → **+2 points**
- HTTP (not HTTPS) → **+1 point**

---

## 🛑 Stop the Server
Press **CTRL+C** in the terminal

---

## ✅ Status
🟢 **All systems operational**
- Web interface: Working
- API endpoints: Working
- URL detection: Working
- All tests: Passing

---

Created: March 3, 2026
