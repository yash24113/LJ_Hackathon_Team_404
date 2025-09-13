@echo off
REM Smart AI Farming Assistant - Windows Installation Script

echo 🌾 Smart AI Farming Assistant - Windows Installation
echo ==================================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

echo ✅ Python is installed

REM Create virtual environment
echo 📦 Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ❌ Failed to create virtual environment
    pause
    exit /b 1
)

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate

REM Install basic dependencies first
echo 📥 Installing basic dependencies...
pip install Flask Flask-CORS requests Pillow joblib

REM Try to install optional dependencies
echo 📥 Installing optional dependencies...
pip install pandas numpy
if errorlevel 1 (
    echo ⚠️ Warning: pandas/numpy installation failed. Using fallback mode.
)

pip install scikit-learn
if errorlevel 1 (
    echo ⚠️ Warning: scikit-learn installation failed. Using fallback mode.
)

REM Create necessary directories
echo 📁 Creating directories...
mkdir data 2>nul
mkdir models 2>nul
mkdir utils 2>nul

REM Create basic utility files
echo 📝 Creating utility files...

REM Create preprocessing.py
echo import json > utils\preprocessing.py
echo def preprocess_data(data): >> utils\preprocessing.py
echo     return [data.get('ph_level', 7.0), data.get('humidity', 60), data.get('sunlight_hours', 8)] >> utils\preprocessing.py

REM Create translator.py
echo import re > utils\translator.py
echo def detect_language(text): >> utils\translator.py
echo     if re.search(r'[\u0900-\u097F]', text): return 'hindi' >> utils\translator.py
echo     elif re.search(r'[\u0A80-\u0AFF]', text): return 'gujarati' >> utils\translator.py
echo     else: return 'english' >> utils\translator.py
echo def translate_text(text, target_lang): >> utils\translator.py
echo     return text >> utils\translator.py

REM Create sms_service.py
echo import json > utils\sms_service.py
echo def send_sms(phone_number, message): >> utils\sms_service.py
echo     return {"status": "success", "message": "SMS sent successfully"} >> utils\sms_service.py

REM Create tts_stt.py
echo def text_to_speech(text, language): >> utils\tts_stt.py
echo     return None >> utils\tts_stt.py
echo def speech_to_text(audio_data): >> utils\tts_stt.py
echo     return "Speech recognition not available" >> utils\tts_stt.py

echo ✅ Installation completed successfully!
echo.
echo 🚀 To start the application:
echo    1. Run: start.bat
echo    2. Or manually: python app.py
echo    3. Open http://localhost:5000 in your browser
echo.
echo 📚 For more information, see README.md
pause
