@echo off
REM Setup script for AI Customer Support Agent (Windows)

echo 🚀 Setting up AI Customer Support Agent...
echo.

REM Check Python version
python --version
echo.

REM Create virtual environment
echo 📦 Creating virtual environment...
python -m venv venv
echo.

REM Activate virtual environment
echo ✅ Activating virtual environment...
call venv\Scripts\activate.bat
echo.

REM Install requirements
echo 📥 Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt
echo.

REM Setup .env file
if not exist ".env" (
    echo 🔑 Creating .env file...
    copy .env.example .env
    echo.
    echo ⚠️  IMPORTANT: Edit .env and add your Groq API key
    echo    Get one free from https://console.groq.com
)

echo.
echo ✨ Setup complete!
echo.
echo Next steps:
echo 1. Get free Groq API key: https://console.groq.com
echo 2. Edit .env and add your GROQ_API_KEY
echo 3. Run: streamlit run app.py
echo.
pause
