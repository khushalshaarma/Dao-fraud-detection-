# DAO Fraud Detection - AI Authentication Module

A complete, production-ready web application for AI-powered fraud detection in decentralized crowdfunding platforms. This module uses advanced AI (Claude, Gemini, or OpenAI) combined with rule-based heuristics to analyze campaign legitimacy and prevent fraud.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🌟 Features

### Core Functionality
- **AI-Powered Analysis**: Integrates with Claude (Anthropic), Gemini (Google), or OpenAI
- **OCR Document Extraction**: Automatically extracts text from uploaded PDFs and images using Tesseract
- **Ensemble Scoring**: Combines AI insights with rule-based heuristics for robust fraud detection
- **Trust Scoring**: Generates trust scores (0-100) with visual progress indicators
- **Risk Assessment**: Classifies campaigns as Low, Medium, or High fraud risk
- **Explainable AI**: Provides detailed flags and explanations for every decision
- **Smart Gating**: Only allows legitimate campaigns (score > 70 or Low risk) to proceed to DAO voting

### User Interface
- **Modern, Futuristic Design**: Glassmorphism cards with cyber-themed blue/green color scheme
- **Responsive Layout**: Works seamlessly on desktop, tablet, and mobile
- **Animated Elements**: Smooth transitions, progress bars, and loading states
- **Real-time Feedback**: Character counters, file validation, and status updates
- **Accessibility**: Keyboard shortcuts and screen-reader friendly

### Technical Features
- **Modular AI Provider**: Easy switching between Anthropic, Gemini, and OpenAI
- **Environment-based Configuration**: Secure API key management via `.env` files
- **Error Handling**: Graceful fallbacks when API is unavailable
- **File Validation**: Size limits, type checking, and secure file handling
- **Production-Ready**: Clean code structure, comprehensive error handling

## 📁 Project Structure

```
dao-fraud-detection/
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── .env                       # Your actual config (create this)
├── uploads/                   # Temporary file storage
├── templates/
│   └── index.html            # Main HTML template
└── static/
    ├── css/
    │   └── style.css         # Modern glassmorphism styles
    └── js/
        └── app.js            # Frontend JavaScript logic
```

## 🚀 Setup Instructions (Windows + VS Code)

### Prerequisites

1. **Python 3.8 or higher**
   - Download from: https://www.python.org/downloads/
   - During installation, check "Add Python to PATH"

2. **Tesseract OCR**
   - Download from: https://github.com/UB-Mannheim/tesseract/wiki
   - Install to: `C:\Program Files\Tesseract-OCR\`
   - Add to system PATH if not automatic

3. **Visual Studio Code**
   - Download from: https://code.visualstudio.com/

4. **Git** (optional, for version control)
   - Download from: https://git-scm.com/download/win

### Step-by-Step Installation

#### 1. Clone or Download the Project

```bash
# Option A: Clone with Git
git clone <your-repo-url>
cd dao-fraud-detection

# Option B: Download ZIP and extract
# Navigate to the extracted folder in terminal
cd path\to\dao-fraud-detection
```

#### 2. Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows Command Prompt:
venv\Scripts\activate

# On Windows PowerShell:
venv\Scripts\Activate.ps1

# On Git Bash:
source venv/Scripts/activate
```

You should see `(venv)` prefix in your terminal.

#### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

#### 4. Configure Environment Variables

```bash
# Copy the example file
copy .env.example .env

# Edit .env file with your favorite editor
notepad .env
```

**Edit `.env` file:**

```env
# Choose your AI provider: 'anthropic', 'gemini', or 'openai'
AI_PROVIDER=anthropic

# Add your API key (get from provider's website)
ANTHROPIC_API_KEY=sk-ant-api03-your-actual-key-here
GEMINI_API_KEY=your_gemini_key_here
OPENAI_API_KEY=sk-your-openai-key-here

# Flask configuration (change secret key for production)
FLASK_SECRET_KEY=your-random-secret-key-here
FLASK_ENV=development
```

**Getting API Keys:**

- **Anthropic Claude**: https://console.anthropic.com/ (Recommended)
- **Google Gemini**: https://makersuite.google.com/app/apikey
- **OpenAI**: https://platform.openai.com/api-keys

#### 5. Configure Tesseract Path (if needed)

If Tesseract is not in your PATH, edit `app.py` line 19:

```python
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
```

#### 6. Run the Application

```bash
python app.py
```

You should see:
```
 * Running on http://0.0.0.0:5000
 * Debug mode: on
```

#### 7. Access the Application

Open your browser and navigate to:
```
http://localhost:5000
```

## 🎯 Usage Guide

### Basic Workflow

1. **Enter Campaign Description**
   - Provide detailed information about the crowdfunding project
   - Minimum 50 characters recommended (100+ for best results)
   - Include specifics: goals, timeline, team, fund usage

2. **Upload Supporting Document (Optional)**
   - Upload business registration, identification, or project docs
   - Supported formats: PDF, JPG, JPEG, PNG
   - Maximum size: 16MB

3. **Click "Analyze Campaign"**
   - AI processes the text and document
   - OCR extracts text from images/PDFs
   - Ensemble scoring combines AI + heuristics

4. **Review Results**
   - **Trust Score**: 0-100 scale with visual progress bar
   - **Fraud Risk**: Low (green), Medium (yellow), High (red)
   - **Detailed Flags**: Specific concerns or positive indicators
   - **AI Verdict**: One-line summary of the assessment

5. **Proceed or Revise**
   - If score > 70 or risk is Low: "Proceed to DAO Voting" enabled
   - Otherwise: Revise campaign and resubmit

### Example Campaign Text

**Good Example** (High Trust Score):
```
We are EcoChain Solutions, a registered B-Corp (Company #12345) seeking $50,000 
to develop sustainable blockchain infrastructure. Our team includes Dr. Jane Smith 
(PhD Computer Science, MIT) and John Doe (former CTO at GreenTech Inc.).

Funds breakdown:
- $25,000: Development (6 months)
- $15,000: Security audits
- $10,000: Community building

Contact: info@ecochain.com | +1-555-0123
Website: www.ecochain.com
LinkedIn: linkedin.com/company/ecochain
```

**Poor Example** (Low Trust Score):
```
Amazing opportunity! Get rich quick! Guaranteed 100% returns in just 30 days!
No risk investment. Limited time only! Act now!
```

## 🔧 Customization

### Switching AI Providers

Edit `.env` file:
```env
AI_PROVIDER=gemini  # Change to: anthropic, gemini, or openai
GEMINI_API_KEY=your_key_here
```

### Adjusting Heuristic Rules

Edit `app.py`, function `apply_heuristic_rules()` (starting line 238):

```python
# Modify risky phrases
risky_phrases = [
    r'\byour_custom_phrase\b',
    # Add more patterns
]

# Adjust score weights
score_adjustments -= 20  # Change penalty/reward values
```

### Customizing UI Colors

Edit `static/css/style.css`, `:root` variables:

```css
:root {
    --primary-blue: #0066FF;     /* Change to your brand color */
    --cyber-green: #00F5FF;      /* Accent color */
    --success: #00D9A3;          /* Success indicators */
    /* ... */
}
```

## 🧪 Testing

### Test with Mock Data

If API keys are not configured, the system falls back to mock results:

```python
{
    "trust_score": 65,
    "fraud_risk": "Medium",
    "flags": ["⚠️ API unavailable - using fallback analysis"],
    "summary": "Unable to perform full AI analysis"
}
```

### Health Check Endpoint

```bash
curl http://localhost:5000/health
```

Response:
```json
{
    "status": "healthy",
    "ai_provider": "anthropic",
    "timestamp": "2024-02-06T10:30:00"
}
```

## 🐛 Troubleshooting

### Common Issues

**1. Tesseract Error: "TesseractNotFoundError"**
```
Solution: Install Tesseract and add to PATH, or set path in app.py line 19
```

**2. API Error: "Invalid API Key"**
```
Solution: Check your .env file, ensure correct key for chosen provider
```

**3. Import Error: "No module named 'flask'"**
```
Solution: Activate virtual environment and run: pip install -r requirements.txt
```

**4. Port Already in Use**
```
Solution: Change port in app.py (last line): app.run(port=5001)
```

**5. File Upload Error**
```
Solution: Ensure 'uploads' folder exists and has write permissions
```

### Debug Mode

Enable verbose logging in `app.py`:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 📊 Scoring System

### Trust Score Calculation

```
Final Score = AI Base Score + Heuristic Adjustments

AI Base Score: 0-100 (from language model)
Heuristic Adjustments: -40 to +25 (from rules)

Adjustments:
  +10: Document provided
  +5:  Contact information found
  +5:  Specific numerical data
  +5:  Detailed description (>500 chars)
  -15: Risky language detected
  -10: Missing contact info
  -10: Too brief (<100 chars)
  -20: No document uploaded
```

### Risk Classification

- **Low Risk**: Score ≥ 70
- **Medium Risk**: Score 40-69
- **High Risk**: Score < 40

## 🔐 Security Considerations

### For Production Deployment

1. **API Keys**: Never commit `.env` file to version control
2. **Secret Key**: Generate strong Flask secret key
3. **File Upload**: Implement virus scanning
4. **Rate Limiting**: Add request throttling
5. **HTTPS**: Use SSL/TLS certificates
6. **CORS**: Configure allowed origins
7. **Input Validation**: Sanitize all user inputs
8. **Database**: Add persistent storage for audit logs

### Example Production Changes

```python
# app.py
from flask_limiter import Limiter
from flask_cors import CORS

limiter = Limiter(app, default_limits=["100 per hour"])
CORS(app, origins=["https://yourdomain.com"])
```

## 📚 Technology Stack

- **Backend**: Python 3.8+, Flask 3.0
- **AI/ML**: Anthropic Claude, Google Gemini, OpenAI GPT
- **OCR**: Tesseract, pytesseract
- **PDF Processing**: PyPDF2, pdf2image
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Styling**: Custom CSS with glassmorphism design
- **Icons**: SVG graphics (embedded)

## 🤝 Contributing

This is an academic/demonstration project. Feel free to:

1. Fork the repository
2. Create feature branches
3. Submit pull requests
4. Report issues
5. Suggest improvements

## 📄 License

MIT License - see LICENSE file for details

## 👥 Authors

Academic Project for DAO-based Crowdfunding Platform

## 🙏 Acknowledgments

- Anthropic for Claude API
- Google for Gemini API
- OpenAI for GPT API
- Tesseract OCR project
- Flask framework community

## 📞 Support

For issues or questions:
1. Check troubleshooting section
2. Review Flask documentation: https://flask.palletsprojects.com/
3. Check AI provider documentation
4. Create GitHub issue with error logs

## 🗺️ Roadmap

Future enhancements:
- [ ] Database integration (PostgreSQL/MongoDB)
- [ ] User authentication system
- [ ] Campaign history and analytics
- [ ] Batch analysis for multiple campaigns
- [ ] Real blockchain integration
- [ ] Advanced visualization dashboard
- [ ] Email notifications
- [ ] API endpoints for external integration
- [ ] Docker containerization
- [ ] Comprehensive test suite

---

**Built with ❤️ for Decentralized Autonomous Organizations**
