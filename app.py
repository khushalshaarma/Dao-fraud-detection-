import os
import re
import json
from datetime import datetime
from werkzeug.utils import secure_filename
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import pytesseract
from PIL import Image
from PyPDF2 import PdfReader
from pdf2image import convert_from_path
import tempfile

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('FLASK_SECRET_KEY', 'dev-secret-key-change-me')
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'pdf'}

# Configure Tesseract path for Windows (adjust if needed)
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_text_from_image(image_path):
    """Extract text from image using Tesseract OCR"""
    try:
        image = Image.open(image_path)
        text = pytesseract.image_to_string(image)
        return text.strip()
    except Exception as e:
        print(f"Error extracting text from image: {e}")
        return ""

def extract_text_from_pdf(pdf_path):
    """Extract text from PDF using PyPDF2 and OCR for images"""
    try:
        text = ""
        # First try text extraction
        reader = PdfReader(pdf_path)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        
        # If minimal text found, try OCR
        if len(text.strip()) < 50:
            with tempfile.TemporaryDirectory() as temp_dir:
                images = convert_from_path(pdf_path, output_folder=temp_dir)
                for img in images:
                    ocr_text = pytesseract.image_to_string(img)
                    text += ocr_text + "\n"
        
        return text.strip()
    except Exception as e:
        print(f"Error extracting text from PDF: {e}")
        return ""

def analyze_with_ai(campaign_text, document_text):
    """
    Analyze campaign and document text using configured AI provider
    Returns: dict with trust_score, fraud_risk, flags, and summary
    """
    ai_provider = os.getenv('AI_PROVIDER', 'anthropic').lower()
    
    # Combine texts for analysis
    full_text = f"Campaign Description:\n{campaign_text}\n\nDocument Content:\n{document_text}"
    
    prompt = f"""You are a fraud detection AI for a crowdfunding platform. Analyze the following campaign and provide a detailed fraud assessment.

{full_text}

Provide your analysis in the following JSON format:
{{
    "trust_score": <number 0-100>,
    "fraud_risk": "<Low/Medium/High>",
    "flags": [
        "Flag 1: Explanation",
        "Flag 2: Explanation",
        "..."
    ],
    "summary": "One-line verdict about this campaign"
}}

Consider these factors:
- Clarity and specificity of the campaign description
- Presence of verifiable information (names, addresses, registration numbers)
- Consistency between campaign text and document
- Use of emotional manipulation or urgency tactics
- Unrealistic promises or guaranteed returns
- Professional presentation vs. amateur quality
- Transparency about fund usage
- Evidence of legitimacy (documents, contacts, etc.)

Respond ONLY with the JSON object, no additional text."""

    try:
        if ai_provider == 'anthropic':
            return analyze_with_anthropic(prompt)
        elif ai_provider == 'gemini':
            return analyze_with_gemini(prompt)
        elif ai_provider == 'openai':
            return analyze_with_openai(prompt)
        else:
            raise ValueError(f"Unknown AI provider: {ai_provider}")
    except Exception as e:
        print(f"AI Analysis Error: {e}")
        # Fallback to mock result
        return get_mock_ai_result()

def analyze_with_anthropic(prompt):
    """Analyze using Anthropic Claude API"""
    import anthropic
    
    api_key = os.getenv('ANTHROPIC_API_KEY')
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY not set")
    
    client = anthropic.Anthropic(api_key=api_key)
    
    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1000,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    
    response_text = message.content[0].text
    # Parse JSON from response
    json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
    if json_match:
        return json.loads(json_match.group())
    return json.loads(response_text)

def analyze_with_gemini(prompt):
    """Analyze using Google Gemini API"""
    import google.generativeai as genai
    
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key:
        raise ValueError("GEMINI_API_KEY not set")
    
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-pro')
    
    response = model.generate_content(prompt)
    response_text = response.text
    
    # Parse JSON from response
    json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
    if json_match:
        return json.loads(json_match.group())
    return json.loads(response_text)

def analyze_with_openai(prompt):
    """Analyze using OpenAI GPT API"""
    from openai import OpenAI
    
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        raise ValueError("OPENAI_API_KEY not set")
    
    client = OpenAI(api_key=api_key)
    
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are a fraud detection AI. Respond only with JSON."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )
    
    response_text = response.choices[0].message.content
    # Parse JSON from response
    json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
    if json_match:
        return json.loads(json_match.group())
    return json.loads(response_text)

def get_mock_ai_result():
    """Fallback mock result if AI API fails"""
    return {
        "trust_score": 65,
        "fraud_risk": "Medium",
        "flags": [
            "⚠️ API unavailable - using fallback analysis",
            "ℹ️ Limited information provided for verification",
            "⚠️ Recommend manual review before proceeding"
        ],
        "summary": "Unable to perform full AI analysis - manual review recommended"
    }

def apply_heuristic_rules(campaign_text, document_text, ai_result):
    """
    Apply rule-based heuristics and ensemble with AI result
    Returns: modified result dict with combined scoring
    """
    flags = list(ai_result.get('flags', []))
    trust_score = ai_result.get('trust_score', 50)
    score_adjustments = 0
    
    # Rule 1: Check for risky phrases
    risky_phrases = [
        r'\b(guaranteed|guarantee)\s+(profit|return|roi)\b',
        r'\b(100%|certain|risk-free)\s+(profit|return)\b',
        r'\bget\s+rich\s+quick\b',
        r'\burgent|act\s+now|limited\s+time\b',
        r'\bno\s+risk\b',
        r'\bdouble\s+your\s+money\b'
    ]
    
    for phrase in risky_phrases:
        if re.search(phrase, campaign_text.lower()):
            flags.append("🚨 Risky Language: Contains suspicious promises or urgency tactics")
            score_adjustments -= 15
            break
    
    # Rule 2: Check campaign length and detail
    if len(campaign_text.strip()) < 100:
        flags.append("⚠️ Insufficient Detail: Campaign description is too brief")
        score_adjustments -= 10
    elif len(campaign_text.strip()) > 500:
        score_adjustments += 5
    
    # Rule 3: Check for document presence and content
    if not document_text or len(document_text.strip()) < 20:
        flags.append("❌ Missing Documentation: No valid document uploaded or extracted")
        score_adjustments -= 20
    else:
        flags.append("✅ Documentation Present: Supporting document provided")
        score_adjustments += 10
    
    # Rule 4: Check for contact information
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    phone_pattern = r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b'
    
    has_contact = (
        re.search(email_pattern, campaign_text) or 
        re.search(phone_pattern, campaign_text) or
        re.search(email_pattern, document_text) or 
        re.search(phone_pattern, document_text)
    )
    
    if has_contact:
        flags.append("✅ Contact Information: Verifiable contact details found")
        score_adjustments += 5
    else:
        flags.append("⚠️ No Contact Info: Missing verifiable contact information")
        score_adjustments -= 10
    
    # Rule 5: Check for numbers and specifics
    numbers_count = len(re.findall(r'\b\d+\b', campaign_text))
    if numbers_count >= 3:
        flags.append("✅ Specific Details: Contains numerical data and specifics")
        score_adjustments += 5
    
    # Apply adjustments
    final_score = max(0, min(100, trust_score + score_adjustments))
    
    # Determine fraud risk based on final score
    if final_score >= 70:
        fraud_risk = "Low"
    elif final_score >= 40:
        fraud_risk = "Medium"
    else:
        fraud_risk = "High"
    
    return {
        'trust_score': final_score,
        'fraud_risk': fraud_risk,
        'flags': flags,
        'summary': ai_result.get('summary', 'Analysis complete'),
        'ai_score': trust_score,
        'heuristic_adjustment': score_adjustments
    }

@app.route('/')
def index():
    """Render main page"""
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    """Main analysis endpoint"""
    try:
        # Get campaign text
        campaign_text = request.form.get('campaign_text', '').strip()
        
        if not campaign_text:
            return jsonify({
                'success': False,
                'error': 'Campaign text is required'
            }), 400
        
        # Handle file upload
        document_text = ""
        if 'document' in request.files:
            file = request.files['document']
            
            if file and file.filename and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                filename = f"{timestamp}_{filename}"
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                
                # Ensure upload folder exists
                os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
                
                file.save(filepath)
                
                # Extract text based on file type
                if filename.lower().endswith('.pdf'):
                    document_text = extract_text_from_pdf(filepath)
                else:
                    document_text = extract_text_from_image(filepath)
                
                # Clean up uploaded file
                try:
                    os.remove(filepath)
                except:
                    pass
        
        # Analyze with AI
        ai_result = analyze_with_ai(campaign_text, document_text)
        
        # Apply heuristic rules and combine
        final_result = apply_heuristic_rules(campaign_text, document_text, ai_result)
        
        # Add metadata
        final_result['success'] = True
        final_result['timestamp'] = datetime.now().isoformat()
        final_result['can_proceed'] = (
            final_result['fraud_risk'] == 'Low' or 
            final_result['trust_score'] > 70
        )
        
        return jsonify(final_result)
    
    except Exception as e:
        print(f"Analysis error: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'ai_provider': os.getenv('AI_PROVIDER', 'anthropic'),
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    # Create upload folder
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    # Run the app
    app.run(debug=True, host='0.0.0.0', port=5000)
