#!/usr/bin/env python3
"""
Quick Fix Script for Smart AI Farming Assistant
Installs only essential dependencies and starts the app
"""

import subprocess
import sys
import os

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

def main():
    """Main function"""
    print("🌾 Smart AI Farming Assistant - Quick Fix")
    print("=" * 50)
    
    # Install only essential packages
    essential_packages = [
        "Flask>=2.0.0",
        "Flask-CORS>=3.0.0", 
        "requests>=2.25.0",
        "Pillow>=8.0.0"
    ]
    
    print("📦 Installing essential packages...")
    for package in essential_packages:
        if not run_command(f"pip install {package}", f"Installing {package}"):
            print(f"⚠️ Warning: Failed to install {package}")
    
    # Create necessary directories
    directories = ['data', 'models', 'utils', 'static/css', 'static/js', 'templates']
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"📁 Created directory: {directory}")
    
    # Create basic utility files
    print("📝 Creating utility files...")
    
    # Create utils/__init__.py
    with open('utils/__init__.py', 'w') as f:
        f.write('# Utils package\n')
    
    # Create basic preprocessing.py
    with open('utils/preprocessing.py', 'w') as f:
        f.write('''def preprocess_data(data):
    """Simple preprocessing function"""
    return [
        data.get('ph_level', 7.0),
        data.get('humidity', 60),
        data.get('sunlight_hours', 8),
        data.get('temperature', 25)
    ]
''')
    
    # Create basic translator.py
    with open('utils/translator.py', 'w') as f:
        f.write('''import re

def detect_language(text):
    """Simple language detection"""
    if re.search(r'[\u0900-\u097F]', text):
        return 'hindi'
    elif re.search(r'[\u0A80-\u0AFF]', text):
        return 'gujarati'
    else:
        return 'english'

def translate_text(text, target_lang):
    """Simple translation (returns original text)"""
    return text
''')
    
    # Create basic sms_service.py
    with open('utils/sms_service.py', 'w') as f:
        f.write('''def send_sms(phone_number, message):
    """Simple SMS simulation"""
    return {"status": "success", "message": f"SMS sent to {phone_number}"}
''')
    
    # Create basic tts_stt.py
    with open('utils/tts_stt.py', 'w') as f:
        f.write('''def text_to_speech(text, language):
    """Simple TTS (returns None)"""
    return None

def speech_to_text(audio_data):
    """Simple STT (returns placeholder)"""
    return "Speech recognition not available"
''')
    
    print("✅ Quick fix completed!")
    print("\n🚀 Now you can start the application:")
    print("   python start-simple.py")
    print("   or")
    print("   python app.py")

if __name__ == "__main__":
    main()
