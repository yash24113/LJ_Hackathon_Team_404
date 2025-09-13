@echo off
REM Smart AI Farming Assistant - Windows Startup Script

echo 🌾 Starting Smart AI Farming Assistant...

REM Check if virtual environment exists
if exist "venv" (
    echo 🔧 Activating virtual environment...
    call venv\Scripts\activate
)

REM Check if Flask is available
python -c "import flask" >nul 2>&1
if errorlevel 1 (
    echo ❌ Flask not installed. Installing basic dependencies...
    pip install Flask Flask-CORS requests Pillow
)

REM Try to start the full application first
echo 🚀 Starting Flask application...
python app.py
if errorlevel 1 (
    echo ⚠️ Full app failed, starting simple mode...
    python start-simple.py
)

pause
