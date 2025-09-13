#!/usr/bin/env python3
"""
Smart AI Farming Assistant - Setup Script
Automates the setup process for the farming assistant application
"""

import os
import sys
import subprocess
import json
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e.stderr}")
        return False

def create_directories():
    """Create necessary directories"""
    directories = [
        'data',
        'models',
        'utils',
        'static/css',
        'static/js',
        'templates'
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"📁 Created directory: {directory}")

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def install_dependencies():
    """Install required Python packages"""
    if not run_command("pip install -r requirements.txt", "Installing dependencies"):
        return False
    return True

def generate_data():
    """Generate training data"""
    if not run_command("python ml/generate_data.py", "Generating training data"):
        return False
    return True

def train_models():
    """Train ML models"""
    if not run_command("python ml/train_models.py", "Training ML models"):
        return False
    return True

def create_config_file():
    """Create configuration file"""
    config = {
        "app": {
            "debug": True,
            "host": "0.0.0.0",
            "port": 5000
        },
        "sms": {
            "enabled": False,
            "account_sid": "",
            "auth_token": "",
            "phone_number": ""
        },
        "weather_api": {
            "enabled": False,
            "api_key": ""
        },
        "market_api": {
            "enabled": False,
            "api_key": ""
        }
    }
    
    with open('config.json', 'w') as f:
        json.dump(config, f, indent=2)
    
    print("📝 Created configuration file: config.json")

def create_startup_script():
    """Create startup script"""
    startup_script = """#!/bin/bash
# Smart AI Farming Assistant - Startup Script

echo "🌾 Starting Smart AI Farming Assistant..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Please run setup.py first."
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Check if models exist
if [ ! -f "models/rainfall_model.pkl" ]; then
    echo "❌ ML models not found. Please run setup.py first."
    exit 1
fi

# Start the application
echo "🚀 Starting Flask application..."
python app.py
"""
    
    with open('start.sh', 'w') as f:
        f.write(startup_script)
    
    # Make executable on Unix systems
    if os.name != 'nt':
        os.chmod('start.sh', 0o755)
    
    print("📝 Created startup script: start.sh")

def create_windows_startup():
    """Create Windows startup script"""
    windows_script = """@echo off
REM Smart AI Farming Assistant - Windows Startup Script

echo 🌾 Starting Smart AI Farming Assistant...

REM Check if virtual environment exists
if not exist "venv" (
    echo ❌ Virtual environment not found. Please run setup.py first.
    pause
    exit /b 1
)

REM Activate virtual environment
call venv\\Scripts\\activate

REM Check if models exist
if not exist "models\\rainfall_model.pkl" (
    echo ❌ ML models not found. Please run setup.py first.
    pause
    exit /b 1
)

REM Start the application
echo 🚀 Starting Flask application...
python app.py
pause
"""
    
    with open('start.bat', 'w') as f:
        f.write(windows_script)
    
    print("📝 Created Windows startup script: start.bat")

def main():
    """Main setup function"""
    print("🌾 Smart AI Farming Assistant - Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create directories
    print("\n📁 Creating directories...")
    create_directories()
    
    # Install dependencies
    print("\n📦 Installing dependencies...")
    if not install_dependencies():
        print("❌ Setup failed during dependency installation")
        sys.exit(1)
    
    # Generate data
    print("\n📊 Generating training data...")
    if not generate_data():
        print("❌ Setup failed during data generation")
        sys.exit(1)
    
    # Train models
    print("\n🤖 Training ML models...")
    if not train_models():
        print("❌ Setup failed during model training")
        sys.exit(1)
    
    # Create configuration files
    print("\n⚙️ Creating configuration files...")
    create_config_file()
    create_startup_script()
    create_windows_startup()
    
    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Configure SMS service in config.json (optional)")
    print("2. Run the application:")
    print("   - Linux/Mac: ./start.sh")
    print("   - Windows: start.bat")
    print("   - Manual: python app.py")
    print("3. Open http://localhost:5000 in your browser")
    print("\n📚 For more information, see README.md")

if __name__ == "__main__":
    main()
