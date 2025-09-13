#!/usr/bin/env python3
"""
Smart AI Farming Assistant - Demo Script
Demonstrates the key features of the farming assistant
"""

import requests
import json
import time
import os

# Demo data
DEMO_WEATHER_DATA = {
    "soil_type": "loamy_soil",
    "ph_level": 6.5,
    "humidity": 65,
    "sunlight_hours": 8
}

DEMO_CROP_DATA = {
    "soil_type": "clay_soil",
    "rainfall_level": "medium_rainfall",
    "temperature": 25
}

DEMO_CHAT_MESSAGES = [
    "Hello, I need help with my wheat crop",
    "What's the weather like today?",
    "Tell me about government schemes",
    "My plants have brown spots on leaves"
]

def print_header(title):
    """Print a formatted header"""
    print("\n" + "=" * 60)
    print(f"🌾 {title}")
    print("=" * 60)

def print_result(title, data):
    """Print formatted result"""
    print(f"\n📊 {title}:")
    print("-" * 40)
    if isinstance(data, dict):
        for key, value in data.items():
            print(f"  {key}: {value}")
    else:
        print(f"  {data}")

def demo_weather_prediction():
    """Demo weather prediction feature"""
    print_header("Weather Prediction Demo")
    
    print("📝 Input Data:")
    for key, value in DEMO_WEATHER_DATA.items():
        print(f"  {key}: {value}")
    
    try:
        response = requests.post('http://localhost:5000/predict_weather', 
                               json=DEMO_WEATHER_DATA)
        if response.status_code == 200:
            result = response.json()
            print_result("Weather Prediction", result)
        else:
            print(f"❌ Error: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to the server")
        print("   Make sure the Flask app is running (python app.py)")

def demo_crop_recommendation():
    """Demo crop recommendation feature"""
    print_header("Crop Recommendation Demo")
    
    print("📝 Input Data:")
    for key, value in DEMO_CROP_DATA.items():
        print(f"  {key}: {value}")
    
    try:
        response = requests.post('http://localhost:5000/get_crop_recommendations', 
                               json=DEMO_CROP_DATA)
        if response.status_code == 200:
            result = response.json()
            print_result("Crop Recommendations", result)
        else:
            print(f"❌ Error: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to the server")

def demo_chatbot():
    """Demo chatbot feature"""
    print_header("AI Chatbot Demo")
    
    for message in DEMO_CHAT_MESSAGES:
        print(f"\n👤 User: {message}")
        
        try:
            response = requests.post('http://localhost:5000/chatbot_api', 
                                   json={"message": message, "language": "english"})
            if response.status_code == 200:
                result = response.json()
                print(f"🤖 AI: {result['response']}")
            else:
                print(f"❌ Error: {response.status_code}")
        except requests.exceptions.ConnectionError:
            print("❌ Error: Could not connect to the server")
        
        time.sleep(1)  # Pause between messages

def demo_market_prices():
    """Demo market prices feature"""
    print_header("Market Prices Demo")
    
    try:
        response = requests.get('http://localhost:5000/get_market_prices')
        if response.status_code == 200:
            result = response.json()
            print_result("Current Market Prices", result)
        else:
            print(f"❌ Error: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to the server")

def demo_government_schemes():
    """Demo government schemes feature"""
    print_header("Government Schemes Demo")
    
    try:
        response = requests.get('http://localhost:5000/get_government_schemes?language=english')
        if response.status_code == 200:
            result = response.json()
            print_result("Government Schemes", result)
        else:
            print(f"❌ Error: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to the server")

def demo_offline_data():
    """Demo offline data feature"""
    print_header("Offline Data Demo")
    
    try:
        response = requests.get('http://localhost:5000/offline_data')
        if response.status_code == 200:
            result = response.json()
            print("📱 Offline Data Available:")
            print(f"  - Crop Recommendations: {len(result['crop_recommendations'])} categories")
            print(f"  - Disease Database: {len(result['disease_database'])} diseases")
            print(f"  - Government Schemes: {len(result['government_schemes']['hindi'])} schemes")
            print(f"  - Market Prices: {len(result['market_prices'])} crops")
        else:
            print(f"❌ Error: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to the server")

def check_server_status():
    """Check if the server is running"""
    try:
        response = requests.get('http://localhost:5000/', timeout=5)
        return response.status_code == 200
    except:
        return False

def main():
    """Main demo function"""
    print("🌾 Smart AI Farming Assistant - Demo")
    print("=" * 60)
    
    # Check if server is running
    if not check_server_status():
        print("❌ Server is not running!")
        print("\n📋 To start the server:")
        print("1. Run: python app.py")
        print("2. Wait for 'Running on http://127.0.0.1:5000'")
        print("3. Then run this demo again")
        return
    
    print("✅ Server is running!")
    print("\n🚀 Starting demo...")
    
    # Run all demos
    demo_weather_prediction()
    demo_crop_recommendation()
    demo_chatbot()
    demo_market_prices()
    demo_government_schemes()
    demo_offline_data()
    
    print_header("Demo Complete")
    print("🎉 All features demonstrated successfully!")
    print("\n📱 Try the web interface at: http://localhost:5000")
    print("📚 For more information, see README.md")

if __name__ == "__main__":
    main()
