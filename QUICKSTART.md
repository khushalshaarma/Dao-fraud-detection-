# Quick Start Guide - Windows

## 🚀 Get Running in 5 Minutes

### 1. Install Prerequisites

**Python** (if not installed):
```
https://www.python.org/downloads/
→ Download Python 3.8+
→ Check "Add Python to PATH" during installation
```

**Tesseract OCR**:
```
https://github.com/UB-Mannheim/tesseract/wiki
→ Download tesseract-ocr-w64-setup-v5.x.x.exe
→ Install to default location
```

### 2. Setup Project

Open Command Prompt or PowerShell in project folder:

```bash
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure API Key

```bash
# Copy example env file
copy .env.example .env

# Edit with Notepad
notepad .env
```

Add your API key (choose ONE):

**Option A - Claude (Recommended):**
```env
AI_PROVIDER=anthropic
ANTHROPIC_API_KEY=sk-ant-api03-your-key-here
```
Get key: https://console.anthropic.com/

**Option B - Gemini:**
```env
AI_PROVIDER=gemini
GEMINI_API_KEY=your-key-here
```
Get key: https://makersuite.google.com/app/apikey

**Option C - OpenAI:**
```env
AI_PROVIDER=openai
OPENAI_API_KEY=sk-your-key-here
```
Get key: https://platform.openai.com/api-keys

### 4. Run Application

```bash
python app.py
```

### 5. Open Browser

Navigate to:
```
http://localhost:5000
```

## ✅ You're Done!

Start analyzing campaigns by:
1. Entering campaign text
2. Uploading a document (optional)
3. Clicking "Analyze Campaign"

## 🆘 Quick Troubleshooting

**"Python not found"**
→ Install Python and check "Add to PATH"

**"Tesseract not found"**
→ Install Tesseract from link above

**"No module named flask"**
→ Run: `pip install -r requirements.txt`

**"Invalid API key"**
→ Check your .env file has correct key

**Port 5000 busy**
→ Edit app.py last line: `app.run(port=5001)`

## 📱 Testing Without API Key

The app works without API keys using mock results!
Just skip the API key setup and run:

```bash
python app.py
```

It will return sample analysis results for testing the UI.

## 🎓 For VS Code Users

1. Open folder in VS Code
2. Press `Ctrl + ~` to open terminal
3. Run the commands above
4. Press `F5` to debug (optional)

## 📧 Need Help?

Check the full README.md for detailed documentation!
