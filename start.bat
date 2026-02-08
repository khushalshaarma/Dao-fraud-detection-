@echo off
echo ========================================
echo DAO Fraud Detection System
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\Scripts\activate.bat" (
    echo [ERROR] Virtual environment not found!
    echo Please run setup first:
    echo   python -m venv venv
    echo   venv\Scripts\activate
    echo   pip install -r requirements.txt
    echo.
    pause
    exit /b 1
)

REM Activate virtual environment
echo [INFO] Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if .env exists
if not exist ".env" (
    echo [WARNING] .env file not found!
    echo Please copy .env.example to .env and add your API key.
    echo.
    echo Creating .env from example...
    copy .env.example .env
    echo.
    echo [ACTION REQUIRED] Edit .env file and add your API key, then run this script again.
    echo.
    pause
    exit /b 1
)

REM Start the application
echo [INFO] Starting Flask application...
echo [INFO] Access at: http://localhost:5000
echo [INFO] Press Ctrl+C to stop
echo.
python app.py

pause
