import os
import pickle
import json
import random
import requests
from datetime import datetime, timedelta
from flask import Flask, render_template, request, jsonify, session, send_from_directory
from flask_cors import CORS
from werkzeug.utils import secure_filename
import base64
import io
import logging

# Optional imports with fallbacks
try:
    import pandas as pd
    import numpy as np
    HAS_PANDAS_NUMPY = True
except ImportError:
    HAS_PANDAS_NUMPY = False
    print("Warning: pandas/numpy not available. Some features may be limited.")

try:
    from PIL import Image
    HAS_PIL = True
except ImportError:
    HAS_PIL = False
    print("Warning: PIL not available. Image processing features disabled.")

try:
    import cv2
    HAS_CV2 = True
except ImportError:
    HAS_CV2 = False
    print("Warning: OpenCV not available. Image processing features disabled.")

# Try to import utility functions
try:
    from utils.preprocessing import preprocess_data
    HAS_PREPROCESSING = True
except ImportError:
    HAS_PREPROCESSING = False
    print("Warning: preprocessing utils not available. Using fallback functions.")

try:
    from utils.translator import translate_text, detect_language
    HAS_TRANSLATION = True
except ImportError:
    HAS_TRANSLATION = False
    print("Warning: translation utils not available. Using fallback functions.")

try:
    from utils.sms_service import send_sms
    HAS_SMS = True
except ImportError:
    HAS_SMS = False
    print("Warning: SMS service not available. SMS features disabled.")

try:
    from utils.tts_stt import text_to_speech, speech_to_text
    HAS_TTS = True
except ImportError:
    HAS_TTS = False
    print("Warning: TTS/STT not available. Voice features disabled.")

try:
    from utils.csv_loader import csv_loader
    HAS_CSV_DATA = True
except ImportError:
    HAS_CSV_DATA = False
    print("Warning: CSV data loader not available. Using fallback responses.")

app = Flask(__name__)
app.secret_key = 'smart_farming_assistant_2024'
CORS(app)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Fallback functions for missing dependencies
def fallback_preprocess_data(data):
    """Fallback preprocessing function"""
    if HAS_PANDAS_NUMPY:
        return preprocess_data(data)
    else:
        # Simple fallback - return basic features
        return [
            data.get('ph_level', 7.0),
            data.get('humidity', 60),
            data.get('sunlight_hours', 8),
            data.get('temperature', 25)
        ]

def fallback_detect_language(text):
    """Fallback language detection"""
    if HAS_TRANSLATION:
        return detect_language(text)
    else:
        # Simple fallback based on character detection
        if any('\u0900' <= char <= '\u097F' for char in text):
            return 'hindi'
        elif any('\u0A80' <= char <= '\u0AFF' for char in text):
            return 'gujarati'
        else:
            return 'english'

def fallback_translate_text(text, target_lang):
    """Fallback translation function"""
    if HAS_TRANSLATION:
        return translate_text(text, target_lang)
    else:
        return text  # Return original text if translation not available

def fallback_send_sms(phone_number, message):
    """Fallback SMS function"""
    if HAS_SMS:
        return send_sms(phone_number, message)
    else:
        return {"status": "error", "message": "SMS service not available"}

def fallback_text_to_speech(text, language):
    """Fallback TTS function"""
    if HAS_TTS:
        return text_to_speech(text, language)
    else:
        return None

# Load trained models
try:
    with open('models/rainfall_model.pkl', 'rb') as f:
        rainfall_model = pickle.load(f)
    with open('models/temp_model.pkl', 'rb') as f:
        temp_model = pickle.load(f)
    with open('models/crop_model.pkl', 'rb') as f:
        crop_model = pickle.load(f)
    with open('models/disease_model.pkl', 'rb') as f:
        disease_model = pickle.load(f)
except FileNotFoundError:
    logger.warning("One or more models not found. Using fallback predictions.")
    rainfall_model, temp_model, crop_model, disease_model = None, None, None, None

# Government schemes database
GOVERNMENT_SCHEMES = {
    'hindi': {
        'pm_kisan': {
            'name': 'PM किसान सम्मान निधि',
            'description': '₹6000 प्रति वर्ष की आय सहायता',
            'eligibility': 'छोटे और सीमांत किसान (2 हेक्टेयर तक)',
            'benefits': 'प्रत्यक्ष लाभ हस्तांतरण, 3 किस्तों में',
            'apply': 'पीएम किसान पोर्टल पर ऑनलाइन आवेदन',
            'contact': '1800-180-1551'
        },
        'kcc': {
            'name': 'किसान क्रेडिट कार्ड',
            'description': 'कम ब्याज दर पर ऋण',
            'eligibility': 'सभी किसान (व्यक्तिगत/संयुक्त)',
            'benefits': '2% ब्याज सब्सिडी, ₹3 लाख तक',
            'apply': 'नजदीकी बैंक में आवेदन',
            'contact': 'बैंक शाखा से संपर्क करें'
        },
        'pmfby': {
            'name': 'प्रधानमंत्री फसल बीमा योजना',
            'description': 'फसल बीमा सुरक्षा',
            'eligibility': 'सभी किसान',
            'benefits': 'फसल नुकसान पर मुआवजा',
            'apply': 'बैंक/कॉपरेटिव सोसाइटी में आवेदन',
            'contact': '1800-180-1551'
        },
        'soil_health': {
            'name': 'मृदा स्वास्थ्य कार्ड योजना',
            'description': 'मुफ्त मिट्टी जांच',
            'eligibility': 'सभी किसान',
            'benefits': 'मिट्टी की गुणवत्ता रिपोर्ट',
            'apply': 'कृषि विभाग में आवेदन',
            'contact': 'कृषि अधिकारी से संपर्क'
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
        },
        'kcc': {
            'name': 'કિસાન ક્રેડિટ કાર્ડ',
            'description': 'ઓછા વ્યાજ દરે લોન',
            'eligibility': 'બધા કિસાનો (વ્યક્તિગત/સંયુક્ત)',
            'benefits': '2% વ્યાજ સબ્સિડી, ₹3 લાખ સુધી',
            'apply': 'નજીકના બેંકમાં અરજી',
            'contact': 'બેંક શાખા સંપર્ક કરો'
        },
        'pmfby': {
            'name': 'પ્રધાનમંત્રી ફસલ બીમા યોજના',
            'description': 'ફસલ બીમા સુરક્ષા',
            'eligibility': 'બધા કિસાનો',
            'benefits': 'ફસલ નુકસાન પર મુઆવજો',
            'apply': 'બેંક/કોપરેટિવ સોસાયટીમાં અરજી',
            'contact': '1800-180-1551'
        },
        'soil_health': {
            'name': 'મૃદા સ્વાસ્થ્ય કાર્ડ યોજના',
            'description': 'મફત માટી તપાસ',
            'eligibility': 'બધા કિસાનો',
            'benefits': 'માટીની ગુણવત્તા રિપોર્ટ',
            'apply': 'કૃષિ વિભાગમાં અરજી',
            'contact': 'કૃષિ અધિકારી સંપર્ક કરો'
        }
    }
}

# Market prices database (mock data - in real implementation, this would be from API)
MARKET_PRICES = {
    'wheat': {'price': 2200, 'unit': 'quintal', 'trend': 'up', 'change': '+5%'},
    'rice': {'price': 1800, 'unit': 'quintal', 'trend': 'stable', 'change': '0%'},
    'cotton': {'price': 6500, 'unit': 'quintal', 'trend': 'down', 'change': '-3%'},
    'sugarcane': {'price': 315, 'unit': 'quintal', 'trend': 'up', 'change': '+2%'},
    'maize': {'price': 1900, 'unit': 'quintal', 'trend': 'stable', 'change': '0%'},
    'soybean': {'price': 4200, 'unit': 'quintal', 'trend': 'up', 'change': '+4%'},
    'groundnut': {'price': 5800, 'unit': 'quintal', 'trend': 'down', 'change': '-2%'},
    'mustard': {'price': 5200, 'unit': 'quintal', 'trend': 'up', 'change': '+6%'},
    'potato': {'price': 1200, 'unit': 'quintal', 'trend': 'stable', 'change': '0%'},
    'onion': {'price': 1800, 'unit': 'quintal', 'trend': 'up', 'change': '+8%'}
}

# Crop recommendations based on soil and weather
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

# Disease database with treatments
DISEASE_DATABASE = {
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
    }
}

@app.route('/')
def home():
    """Renders the main homepage."""
    return render_template('index.html')

@app.route('/chatbot')
def chatbot():
    """Renders the chatbot page."""
    return render_template('chatbot.html')

@app.route('/disease')
def disease():
    """Renders the disease detection page."""
    return render_template('disease.html')

@app.route('/offline')
def offline():
    """Renders the offline fallback page."""
    return render_template('offline.html')

@app.route('/predict_weather', methods=['POST'])
def predict_weather():
    """API endpoint to predict rainfall and temperature."""
    try:
        data = request.json
        features = fallback_preprocess_data(data)
        
        # Make predictions
        if rainfall_model and temp_model:
            rainfall_pred = rainfall_model.predict([features])[0]
            temp_pred = temp_model.predict([features])[0]
        else:
            # Fallback predictions based on simple rules
            ph = data.get('ph_level', 7.0)
            humidity = data.get('humidity', 60)
            sunlight = data.get('sunlight_hours', 8)
            
            # Simple rule-based predictions
            rainfall_pred = max(0, humidity * 0.5 + sunlight * 2 + random.uniform(-5, 5))
            temp_pred = 20 + sunlight * 1.5 + random.uniform(-3, 3)
        
        return jsonify({
            'rainfall': round(rainfall_pred, 2),
            'temperature': round(temp_pred, 2)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/recommend_crop', methods=['POST'])
def recommend_crop():
    """API endpoint to recommend a crop based on soil data."""
    try:
        data = request.json
        features = fallback_preprocess_data(data)
        
        # Make crop recommendation
        if crop_model:
            crop_pred = crop_model.predict([features])[0]
        else:
            # Fallback crop recommendation based on simple rules
            soil_type = data.get('soil_type', 'loamy_soil')
            rainfall = data.get('rainfall', 50)
            temp = data.get('temperature', 25)
            
            if soil_type == 'clay_soil' and rainfall > 80:
                crop_pred = 'rice'
            elif soil_type == 'sandy_soil' and rainfall < 40:
                crop_pred = 'millet'
            elif temp > 20 and temp < 30:
                crop_pred = 'wheat'
            else:
                crop_pred = 'maize'
        
        return jsonify({'crop': crop_pred})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/chatbot_api', methods=['POST'])
def chatbot_api():
    """Enhanced API endpoint for the multilingual chatbot."""
    try:
        data = request.json
        user_message = data.get('message', '').lower()
        language = data.get('language', 'english')
        
        # Detect language if not provided
        if language == 'auto':
            language = fallback_detect_language(user_message)
        
        # Enhanced chatbot responses
        if any(word in user_message for word in ['weather', 'rain', 'temperature', 'मौसम', 'बारिश', 'तापमान', 'હવામાન', 'વરસાદ']):
            response = get_weather_advice(language)
        elif any(word in user_message for word in ['crop', 'plant', 'फसल', 'बीज', 'ફસલ', 'બીજ']):
            response = get_crop_advice(language)
        elif any(word in user_message for word in ['disease', 'sick', 'रोग', 'बीमारी', 'રોગ', 'બીમારી']):
            response = get_disease_advice(language)
        elif any(word in user_message for word in ['scheme', 'government', 'योजना', 'सरकार', 'યોજના', 'સરકાર']):
            response = get_scheme_info(language)
        elif any(word in user_message for word in ['price', 'market', 'भाव', 'बाजार', 'ભાવ', 'બજાર']):
            response = get_market_info(language)
        elif any(word in user_message for word in ['help', 'सहायता', 'મદદ']):
            response = get_help_info(language)
        else:
            response = get_general_response(language)
        
        return jsonify({'response': response, 'language': language})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def get_weather_advice(language):
    """Get weather-related advice in specified language using CSV data."""
    if HAS_CSV_DATA:
        current_month = datetime.now().strftime('%B').lower()
        weather_info = csv_loader.get_weather_advice(current_month)
        
        if weather_info:
            if language == 'hindi':
                return f"वर्तमान महीना ({weather_info['month']}): औसत वर्षा {weather_info['avg_rainfall']}mm, तापमान {weather_info['avg_temperature']}°C, आर्द्रता {weather_info['avg_humidity']}%. {weather_info['recommendations']}"
            elif language == 'gujarati':
                return f"વર્તમાન મહિનો ({weather_info['month']}): સરેરાશ વરસાદ {weather_info['avg_rainfall']}mm, તાપમાન {weather_info['avg_temperature']}°C, ભેજ {weather_info['avg_humidity']}%. {weather_info['recommendations']}"
            else:
                return f"Current month ({weather_info['month']}): Average rainfall {weather_info['avg_rainfall']}mm, temperature {weather_info['avg_temperature']}°C, humidity {weather_info['avg_humidity']}%. {weather_info['recommendations']}"
    
    # Fallback response
    if language == 'hindi':
        return "मैं मौसम की भविष्यवाणी कर सकता हूं। मुझे बताएं कि आपके क्षेत्र में कैसी मिट्टी है और मैं आपको बारिश और तापमान का पूर्वानुमान दूंगा।"
    elif language == 'gujarati':
        return "હું હવામાનની આગાહી કરી શકું છું. મને કહો કે તમારા વિસ્તારમાં કેવી માટી છે અને હું તમને વરસાદ અને તાપમાનની આગાહી આપીશ."
    else:
        return "I can predict weather conditions for your area. Tell me about your soil type and I'll provide rainfall and temperature forecasts."

def get_crop_advice(language):
    """Get crop-related advice in specified language using CSV data."""
    if HAS_CSV_DATA:
        # Get some popular crops for demonstration
        popular_crops = ['wheat', 'rice', 'maize', 'cotton', 'sugarcane']
        crop_info = []
        
        for crop_name in popular_crops:
            crop_data = csv_loader.get_crop_by_name(crop_name)
            if crop_data:
                crop_info.append(f"{crop_data['crop']} ({crop_data['season']})")
        
        if language == 'hindi':
            return f"मैं आपकी मिट्टी और मौसम के अनुसार सबसे अच्छी फसलों की सिफारिश कर सकता हूं। लोकप्रिय फसलें: {', '.join(crop_info)}। मुझे आपकी मिट्टी का प्रकार और क्षेत्र बताएं।"
        elif language == 'gujarati':
            return f"હું તમારી માટી અને હવામાન મુજબ શ્રેષ્ઠ ફસલોની ભલામણ કરી શકું છું. લોકપ્રિય ફસલો: {', '.join(crop_info)}. મને તમારી માટીનો પ્રકાર અને વિસ્તાર કહો."
        else:
            return f"I can recommend the best crops based on your soil type and weather conditions. Popular crops: {', '.join(crop_info)}. Tell me about your soil and region."
    
    # Fallback response
    if language == 'hindi':
        return "मैं आपकी मिट्टी और मौसम के अनुसार सबसे अच्छी फसलों की सिफारिश कर सकता हूं। मुझे आपकी मिट्टी का प्रकार और क्षेत्र बताएं।"
    elif language == 'gujarati':
        return "હું તમારી માટી અને હવામાન મુજબ શ્રેષ્ઠ ફસલોની ભલામણ કરી શકું છું. મને તમારી માટીનો પ્રકાર અને વિસ્તાર કહો."
    else:
        return "I can recommend the best crops based on your soil type and weather conditions. Tell me about your soil and region."

def get_disease_advice(language):
    """Get disease-related advice in specified language using CSV data."""
    if HAS_CSV_DATA:
        # Get some common diseases for demonstration
        common_diseases = ['rust', 'blight', 'powdery_mildew', 'leaf_spot']
        disease_info = []
        
        for disease_name in common_diseases:
            disease_data = csv_loader.get_disease_info(disease_name)
            if disease_data:
                disease_info.append(f"{disease_data['disease']} ({disease_data['crop']})")
        
        if language == 'hindi':
            return f"मैं पौधों की बीमारियों की पहचान और उपचार में मदद कर सकता हूं। सामान्य बीमारियां: {', '.join(disease_info)}। पौधे की तस्वीर भेजें या लक्षण बताएं।"
        elif language == 'gujarati':
            return f"હું છોડની બીમારીઓની ઓળખ અને સારવારમાં મદદ કરી શકું છું. સામાન્ય બીમારીઓ: {', '.join(disease_info)}. છોડની ફોટો મોકલો અથવા લક્ષણો કહો."
        else:
            return f"I can help identify and treat plant diseases. Common diseases: {', '.join(disease_info)}. Send a photo of your plant or describe the symptoms."
    
    # Fallback response
    if language == 'hindi':
        return "मैं पौधों की बीमारियों की पहचान और उपचार में मदद कर सकता हूं। पौधे की तस्वीर भेजें या लक्षण बताएं।"
    elif language == 'gujarati':
        return "હું છોડની બીમારીઓની ઓળખ અને સારવારમાં મદદ કરી શકું છું. છોડની ફોટો મોકલો અથવા લક્ષણો કહો."
    else:
        return "I can help identify and treat plant diseases. Send a photo of your plant or describe the symptoms."

def get_scheme_info(language):
    """Get government scheme information in specified language."""
    if language == 'hindi':
        return "मैं सरकारी योजनाओं के बारे में जानकारी दे सकता हूं। PM किसान, किसान क्रेडिट कार्ड, फसल बीमा आदि के बारे में पूछें।"
    elif language == 'gujarati':
        return "હું સરકારી યોજનાઓ વિશે માહિતી આપી શકું છું. PM કિસાન, કિસાન ક્રેડિટ કાર્ડ, ફસલ બીમા વગેરે વિશે પૂછો."
    else:
        return "I can provide information about government schemes. Ask about PM Kisan, KCC, crop insurance, etc."

def get_market_info(language):
    """Get market price information in specified language using CSV data."""
    if HAS_CSV_DATA:
        # Get top 5 crops with their prices
        top_crops = ['wheat', 'rice', 'maize', 'cotton', 'sugarcane']
        price_info = []
        
        for crop_name in top_crops:
            market_data = csv_loader.get_market_prices(crop_name)
            if market_data:
                price_info.append(f"{market_data['crop']}: ₹{market_data['current_price']}/{market_data['unit']} ({market_data['change_percent']})")
        
        if language == 'hindi':
            return f"मैं वर्तमान बाजार भाव और रुझान बता सकता हूं। शीर्ष फसलों की कीमतें: {', '.join(price_info)}। किस फसल की कीमत जानना चाहते हैं?"
        elif language == 'gujarati':
            return f"હું વર્તમાન બજાર ભાવ અને વલણો કહી શકું છું. ટોચની ફસલોની કિંમતો: {', '.join(price_info)}. કઈ ફસલની કિંમત જાણવી છે?"
        else:
            return f"I can provide current market prices and trends. Top crop prices: {', '.join(price_info)}. Which crop price would you like to know?"
    
    # Fallback response
    if language == 'hindi':
        return "मैं वर्तमान बाजार भाव और रुझान बता सकता हूं। किस फसल की कीमत जानना चाहते हैं?"
    elif language == 'gujarati':
        return "હું વર્તમાન બજાર ભાવ અને વલણો કહી શકું છું. કઈ ફસલની કિંમત જાણવી છે?"
    else:
        return "I can provide current market prices and trends. Which crop price would you like to know?"

def get_help_info(language):
    """Get help information in specified language."""
    if language == 'hindi':
        return "मैं आपकी कृषि संबंधी सभी समस्याओं में मदद कर सकता हूं। मौसम, फसल, बीमारी, योजना या बाजार भाव के बारे में पूछें।"
    elif language == 'gujarati':
        return "હું તમારી કૃષિ સંબંધિત બધી સમસ્યાઓમાં મદદ કરી શકું છું. હવામાન, ફસલ, બીમારી, યોજના અથવા બજાર ભાવ વિશે પૂછો."
    else:
        return "I can help with all your farming needs. Ask about weather, crops, diseases, schemes, or market prices."

def get_general_response(language):
    """Get general response in specified language."""
    if language == 'hindi':
        return "नमस्ते! मैं आपका स्मार्ट कृषि सहायक हूं। मैं मौसम भविष्यवाणी, फसल सिफारिश, बीमारी पहचान और सरकारी योजनाओं में मदद कर सकता हूं।"
    elif language == 'gujarati':
        return "નમસ્તે! હું તમારો સ્માર્ટ કૃષિ સહાયક છું. હું હવામાન આગાહી, ફસલ ભલામણ, બીમારી ઓળખ અને સરકારી યોજનાઓમાં મદદ કરી શકું છું."
    else:
        return "Hello! I'm your Smart Farming Assistant. I can help with weather prediction, crop recommendations, disease detection, and government schemes."

@app.route('/detect_disease', methods=['POST'])
def detect_disease():
    """Enhanced API endpoint for plant disease detection."""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file part'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No selected file'}), 400
            
        # Read and process image
        if HAS_PIL:
            image = Image.open(file.stream)
            image = image.convert('RGB')
            image = image.resize((224, 224))
            
            # Convert to numpy array for model prediction
            if HAS_PANDAS_NUMPY:
                img_array = np.array(image) / 255.0
                img_array = np.expand_dims(img_array, axis=0)
            else:
                img_array = None
        else:
            img_array = None
        
        # Mock disease detection (in real implementation, use trained model)
        diseases = ['rust', 'blight', 'powdery_mildew', 'healthy']
        predicted_disease = random.choice(diseases)
        confidence = random.uniform(85, 98)
        
        # Get disease information
        if predicted_disease in DISEASE_DATABASE:
            disease_info = DISEASE_DATABASE[predicted_disease]
        else:
            disease_info = {
                'symptoms': 'No visible disease symptoms',
                'treatment': 'Continue regular care',
                'prevention': 'Maintain good plant health',
                'natural_remedy': 'Regular watering and proper nutrition'
            }
        
        return jsonify({
            'disease': predicted_disease,
            'confidence': round(confidence, 2),
            'symptoms': disease_info['symptoms'],
            'treatment': disease_info['treatment'],
            'prevention': disease_info['prevention'],
            'natural_remedy': disease_info['natural_remedy']
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/get_market_prices', methods=['GET'])
def get_market_prices():
    """API endpoint to get current market prices using CSV data."""
    try:
        crop = request.args.get('crop', '')
        
        if HAS_CSV_DATA:
            if crop:
                market_data = csv_loader.get_market_prices(crop)
                if market_data:
                    return jsonify(market_data)
                else:
                    return jsonify({'error': 'Crop not found'}), 404
            else:
                # Return all market data
                all_market_data = csv_loader.get_market_prices()
                return jsonify(all_market_data)
        
        # Fallback to database
        if crop and crop.lower() in MARKET_PRICES:
            return jsonify(MARKET_PRICES[crop.lower()])
        else:
            return jsonify(MARKET_PRICES)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/get_government_schemes', methods=['GET'])
def get_government_schemes():
    """API endpoint to get government schemes information."""
    try:
        language = request.args.get('language', 'hindi')
        scheme_type = request.args.get('scheme', '')
        
        if language in GOVERNMENT_SCHEMES:
            schemes = GOVERNMENT_SCHEMES[language]
            if scheme_type and scheme_type in schemes:
                return jsonify(schemes[scheme_type])
            else:
                return jsonify(schemes)
        else:
            return jsonify({'error': 'Language not supported'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/get_crop_recommendations', methods=['POST'])
def get_crop_recommendations():
    """API endpoint to get crop recommendations based on soil and weather using CSV data."""
    try:
        data = request.json
        soil_type = data.get('soil_type', 'loamy_soil')
        rainfall_level = data.get('rainfall_level', 'medium_rainfall')
        temperature = data.get('temperature', 25)
        
        if HAS_CSV_DATA:
            # Get recommendations from CSV data
            recommendations = csv_loader.get_crop_recommendations(soil_type, rainfall_level, temperature)
            
            if recommendations:
                return jsonify({
                    'recommendations': recommendations,
                    'soil_type': soil_type,
                    'rainfall_level': rainfall_level,
                    'temperature': temperature,
                    'source': 'csv_data'
                })
        
        # Fallback to database recommendations
        if soil_type in CROP_RECOMMENDATIONS and rainfall_level in CROP_RECOMMENDATIONS[soil_type]:
            recommendations = CROP_RECOMMENDATIONS[soil_type][rainfall_level]
            return jsonify({
                'recommendations': recommendations,
                'soil_type': soil_type,
                'rainfall_level': rainfall_level,
                'source': 'fallback_data'
            })
        else:
            return jsonify({'error': 'Invalid soil type or rainfall level'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/send_sms', methods=['POST'])
def send_sms_endpoint():
    """API endpoint to send SMS notifications."""
    try:
        data = request.json
        phone_number = data.get('phone_number')
        message = data.get('message')
        language = data.get('language', 'english')
        
        if not phone_number or not message:
            return jsonify({'error': 'Phone number and message are required'}), 400
        
        # Send SMS using the SMS service
        result = fallback_send_sms(phone_number, message)
        return jsonify({'status': 'success', 'result': result})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/text_to_speech', methods=['POST'])
def text_to_speech_endpoint():
    """API endpoint for text-to-speech conversion."""
    try:
        data = request.json
        text = data.get('text')
        language = data.get('language', 'english')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        # Convert text to speech
        audio_data = fallback_text_to_speech(text, language)
        return jsonify({'audio': audio_data})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/offline_data', methods=['GET'])
def get_offline_data():
    """API endpoint to get essential data for offline mode."""
    try:
        offline_data = {
            'crop_recommendations': CROP_RECOMMENDATIONS,
            'disease_database': DISEASE_DATABASE,
            'government_schemes': {
                'hindi': {k: {key: val for key, val in v.items() if key != 'contact'} 
                         for k, v in GOVERNMENT_SCHEMES['hindi'].items()},
                'gujarati': {k: {key: val for key, val in v.items() if key != 'contact'} 
                            for k, v in GOVERNMENT_SCHEMES['gujarati'].items()}
            },
            'market_prices': MARKET_PRICES
        }
        return jsonify(offline_data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)