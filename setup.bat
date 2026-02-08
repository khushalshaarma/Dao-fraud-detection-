@echo off
echo ========================================
echo DAO Fraud Detection - Setup Script
echo ========================================
echo.

REM Check Python installation
echo [1/5] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH!
    echo Please install Python 3.8+ from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    echo.
    pause
    exit /b 1
)
python --version
echo.

REM Create virtual environment
echo [2/5] Creating virtual environment...
if exist "venv" (
    echo Virtual environment already exists. Skipping...
) else (
    python -m venv venv
    echo Virtual environment created successfully!
)
echo.

REM Activate virtual environment
echo [3/5] Activating virtual environment...
call venv\Scripts\activate.bat
echo.

REM Upgrade pip
echo [4/5] Upgrading pip...
python -m pip install --upgrade pip --quiet
echo pip upgraded successfully!
echo.

REM Install requirements
echo [5/5] Installing dependencies...
echo This may take a few minutes...
pip install -r requirements.txt
echo.

REM Create .env file
if not exist ".env" (
    echo Creating .env file from template...
    copy .env.example .env
    echo.
    echo [ACTION REQUIRED]
    echo Please edit the .env file and add your API key:
    echo   1. Open .env in a text editor
    echo   2. Choose AI provider: anthropic, gemini, or openai
    echo   3. Add your API key for the chosen provider
    echo.
    echo API Keys can be obtained from:
    echo   - Anthropic Claude: https://console.anthropic.com/
    echo   - Google Gemini: https://makersuite.google.com/app/apikey
    echo   - OpenAI: https://platform.openai.com/api-keys
    echo.
) else (
    echo .env file already exists. Skipping...
    echo.
)

REM Create uploads directory
if not exist "uploads" (
    mkdir uploads
    echo Created uploads directory.
)

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo   1. Configure your API key in .env file
echo   2. Run: start.bat (or python app.py)
echo   3. Open browser: http://localhost:5000
echo.
echo For Tesseract OCR:
echo   Download from: https://github.com/UB-Mannheim/tesseract/wiki
echo   Install to: C:\Program Files\Tesseract-OCR\
echo.
pause
