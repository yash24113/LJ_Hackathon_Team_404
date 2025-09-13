#!/usr/bin/env python3
"""
Smart AI Farming Assistant - Simple Startup Script
Works even without all dependencies installed
"""

import sys
import os
import json
import random
from datetime import datetime

# Check if Flask is available
try:
    from flask import Flask, render_template, request, jsonify
    from flask_cors import CORS
    HAS_FLASK = True
except ImportError:
    print("❌ Flask not installed. Please run: pip install Flask Flask-CORS")
    sys.exit(1)

# Create a simple Flask app
app = Flask(__name__)
app.secret_key = 'smart_farming_assistant_2024'
CORS(app)

# Simple fallback data
CROP_RECOMMENDATIONS = {
    'clay_soil': {
        'high_rainfall': ['rice', 'sugarcane', 'banana'],
        'medium_rainfall': ['wheat', 'maize', 'soybean'],
        'low_rainfall': ['millet', 'groundnut', 'cotton']
    },
    'sandy_soil': {
        'high_rainfall': ['coconut', 'cashew', 'mango'],
        'medium_rainfall': ['groundnut', 'sunflower', 'cotton'],
        'low_rainfall': ['millet', 'sorghum', 'pearl_millet']
    },
    'loamy_soil': {
        'high_rainfall': ['rice', 'wheat', 'sugarcane'],
        'medium_rainfall': ['maize', 'soybean', 'cotton'],
        'low_rainfall': ['millet', 'groundnut', 'mustard']
    }
}

MARKET_PRICES = {
    'wheat': {'price': 2200, 'unit': 'quintal', 'trend': 'up', 'change': '+5%'},
    'rice': {'price': 1800, 'unit': 'quintal', 'trend': 'stable', 'change': '0%'},
    'cotton': {'price': 6500, 'unit': 'quintal', 'trend': 'down', 'change': '-3%'},
    'sugarcane': {'price': 315, 'unit': 'quintal', 'trend': 'up', 'change': '+2%'},
    'maize': {'price': 1900, 'unit': 'quintal', 'trend': 'stable', 'change': '0%'}
}

GOVERNMENT_SCHEMES = {
    'hindi': {
        'pm_kisan': {
            'name': 'PM किसान सम्मान निधि',
            'description': '₹6000 प्रति वर्ष की आय सहायता',
            'eligibility': 'छोटे और सीमांत किसान (2 हेक्टेयर तक)',
            'benefits': 'प्रत्यक्ष लाभ हस्तांतरण, 3 किस्तों में',
            'apply': 'पीएम किसान पोर्टल पर ऑनलाइन आवेदन',
            'contact': '1800-180-1551'
        }
    },
    'gujarati': {
        'pm_kisan': {
            'name': 'PM કિસાન સમ્માન નિધિ',
            'description': '₹6000 દર વર્ષે આવક સહાય',
            'eligibility': 'નાના અને સીમાંત કિસાનો (2 હેક્ટર સુધી)',
            'benefits': 'પ્રત્યક્ષ લાભ હસ્તાંતરણ, 3 કિસ્તોમાં',
            'apply': 'PM કિસાન પોર્ટલ પર ઓનલાઇન અરજી',
            'contact': '1800-180-1551'
        }
    }
}

@app.route('/')
def home():
    """Homepage"""
    return render_template('index.html')

@app.route('/chatbot')
def chatbot():
    """Chatbot page"""
    return render_template('chatbot.html')

@app.route('/disease')
def disease():
    """Disease detection page"""
    return render_template('disease.html')

@app.route('/offline')
def offline():
    """Offline page"""
    return render_template('offline.html')

@app.route('/predict_weather', methods=['POST'])
def predict_weather():
    """Simple weather prediction"""
    try:
        data = request.json
        ph = data.get('ph_level', 7.0)
        humidity = data.get('humidity', 60)
        sunlight = data.get('sunlight_hours', 8)
        
        # Simple rule-based predictions
        rainfall = max(0, humidity * 0.5 + sunlight * 2 + random.uniform(-5, 5))
        temperature = 20 + sunlight * 1.5 + random.uniform(-3, 3)
        
        return jsonify({
            'rainfall': round(rainfall, 2),
            'temperature': round(temperature, 2)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/get_crop_recommendations', methods=['POST'])
def get_crop_recommendations():
    """Simple crop recommendations"""
    try:
        data = request.json
        soil_type = data.get('soil_type', 'loamy_soil')
        rainfall_level = data.get('rainfall_level', 'medium_rainfall')
        
        if soil_type in CROP_RECOMMENDATIONS and rainfall_level in CROP_RECOMMENDATIONS[soil_type]:
            recommendations = CROP_RECOMMENDATIONS[soil_type][rainfall_level]
        else:
            recommendations = ['wheat', 'maize', 'rice']
        
        return jsonify({
            'recommendations': recommendations,
            'soil_type': soil_type,
            'rainfall_level': rainfall_level
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/chatbot_api', methods=['POST'])
def chatbot_api():
    """Simple chatbot"""
    try:
        data = request.json
        user_message = data.get('message', '').lower()
        language = data.get('language', 'english')
        
        # Simple responses
        if 'weather' in user_message or 'मौसम' in user_message or 'હવામાન' in user_message:
            response = "I can help with weather predictions. Use the weather prediction feature on the homepage."
        elif 'crop' in user_message or 'फसल' in user_message or 'ફસલ' in user_message:
            response = "I can recommend crops based on your soil and weather conditions. Try the crop recommendation feature."
        elif 'disease' in user_message or 'रोग' in user_message or 'રોગ' in user_message:
            response = "I can help identify plant diseases. Upload an image in the disease detection section."
        elif 'scheme' in user_message or 'योजना' in user_message or 'યોજના' in user_message:
            response = "I can provide information about government schemes. Check the offline mode for scheme details."
        else:
            response = "Hello! I'm your Smart Farming Assistant. I can help with weather prediction, crop recommendations, disease detection, and government schemes."
        
        return jsonify({'response': response, 'language': language})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/get_market_prices', methods=['GET'])
def get_market_prices():
    """Get market prices"""
    try:
        return jsonify(MARKET_PRICES)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/get_government_schemes', methods=['GET'])
def get_government_schemes():
    """Get government schemes"""
    try:
        language = request.args.get('language', 'hindi')
        if language in GOVERNMENT_SCHEMES:
            return jsonify(GOVERNMENT_SCHEMES[language])
        else:
            return jsonify(GOVERNMENT_SCHEMES['hindi'])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/detect_disease', methods=['POST'])
def detect_disease():
    """Simple disease detection"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file part'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No selected file'}), 400
        
        # Simple mock detection
        diseases = ['rust', 'blight', 'powdery_mildew', 'healthy']
        predicted_disease = random.choice(diseases)
        confidence = random.uniform(85, 98)
        
        disease_info = {
            'rust': {
                'symptoms': 'Orange or brown spots on leaves',
                'treatment': 'Apply fungicide, remove infected leaves',
                'prevention': 'Proper spacing, good air circulation',
                'natural_remedy': 'Neem oil spray, baking soda solution'
            },
            'blight': {
                'symptoms': 'Dark spots on leaves and stems',
                'treatment': 'Copper-based fungicide',
                'prevention': 'Crop rotation, avoid overhead watering',
                'natural_remedy': 'Garlic spray, copper sulfate'
            },
            'powdery_mildew': {
                'symptoms': 'White powdery coating on leaves',
                'treatment': 'Sulfur-based fungicide',
                'prevention': 'Good air circulation, proper spacing',
                'natural_remedy': 'Milk spray, baking soda solution'
            },
            'healthy': {
                'symptoms': 'No visible disease symptoms',
                'treatment': 'Continue regular care',
                'prevention': 'Maintain good plant health',
                'natural_remedy': 'Regular watering and proper nutrition'
            }
        }
        
        info = disease_info.get(predicted_disease, disease_info['healthy'])
        
        return jsonify({
            'disease': predicted_disease,
            'confidence': round(confidence, 2),
            'symptoms': info['symptoms'],
            'treatment': info['treatment'],
            'prevention': info['prevention'],
            'natural_remedy': info['natural_remedy']
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/send_sms', methods=['POST'])
def send_sms():
    """Simple SMS simulation"""
    try:
        data = request.json
        phone_number = data.get('phone_number')
        message = data.get('message')
        
        if not phone_number or not message:
            return jsonify({'error': 'Phone number and message are required'}), 400
        
        # Simulate SMS sending
        return jsonify({
            'status': 'success',
            'message': f'SMS sent to {phone_number}: {message[:50]}...'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/offline_data', methods=['GET'])
def get_offline_data():
    """Get offline data"""
    try:
        return jsonify({
            'crop_recommendations': CROP_RECOMMENDATIONS,
            'market_prices': MARKET_PRICES,
            'government_schemes': GOVERNMENT_SCHEMES
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def main():
    """Main function"""
    print("🌾 Smart AI Farming Assistant - Simple Mode")
    print("=" * 50)
    print("✅ Running in simple mode (no ML models required)")
    print("🌐 Starting web server...")
    print("📱 Open http://localhost:5000 in your browser")
    print("🛑 Press Ctrl+C to stop")
    print("=" * 50)
    
    try:
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")

if __name__ == "__main__":
    main()
