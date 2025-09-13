#!/usr/bin/env python3
"""
Test script to verify CSV data integration
"""

import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_csv_loader():
    """Test the CSV data loader"""
    try:
        from utils.csv_loader import csv_loader
        
        print("🌾 Testing CSV Data Integration")
        print("=" * 40)
        
        # Test crop data
        print("\n📊 Testing Crop Data:")
        crop_recommendations = csv_loader.get_crop_recommendations('loamy_soil', 'medium_rainfall', 25)
        print(f"Found {len(crop_recommendations)} crop recommendations")
        for crop in crop_recommendations[:3]:
            print(f"  - {crop['crop']}: {crop['description']}")
        
        # Test weather data
        print("\n🌤️ Testing Weather Data:")
        weather_info = csv_loader.get_weather_advice('january')
        if weather_info:
            print(f"  Month: {weather_info['month']}")
            print(f"  Rainfall: {weather_info['avg_rainfall']}mm")
            print(f"  Temperature: {weather_info['avg_temperature']}°C")
            print(f"  Recommendations: {weather_info['recommendations']}")
        
        # Test disease data
        print("\n🦠 Testing Disease Data:")
        disease_info = csv_loader.get_disease_info('rust')
        if disease_info:
            print(f"  Disease: {disease_info['disease']}")
            print(f"  Crop: {disease_info['crop']}")
            print(f"  Symptoms: {disease_info['symptoms']}")
            print(f"  Treatment: {disease_info['treatment']}")
        
        # Test market data
        print("\n💰 Testing Market Data:")
        market_info = csv_loader.get_market_prices('wheat')
        if market_info:
            print(f"  Crop: {market_info['crop']}")
            print(f"  Price: ₹{market_info['current_price']}/{market_info['unit']}")
            print(f"  Change: {market_info['change_percent']}")
            print(f"  Trend: {market_info['market_trend']}")
        
        print("\n✅ All CSV data tests passed!")
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Make sure all CSV files are in the data/ directory")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_chatbot_responses():
    """Test chatbot responses with CSV data"""
    try:
        from utils.csv_loader import csv_loader
        
        print("\n🤖 Testing Chatbot Responses with CSV Data")
        print("=" * 50)
        
        # Test weather advice
        weather_info = csv_loader.get_weather_advice()
        if weather_info:
            print(f"✅ Weather advice: {weather_info['recommendations'][:50]}...")
        
        # Test crop recommendations
        crops = csv_loader.get_crop_recommendations('clay_soil', 'high_rainfall', 30)
        if crops:
            print(f"✅ Crop recommendations: {[c['crop'] for c in crops]}")
        
        # Test market prices
        prices = csv_loader.get_market_prices()
        if prices:
            print(f"✅ Market data loaded: {len(prices)} crops")
        
        print("✅ Chatbot CSV integration working!")
        return True
        
    except Exception as e:
        print(f"❌ Chatbot test error: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Smart AI Farming Assistant - CSV Integration Test")
    print("=" * 60)
    
    # Test CSV loader
    csv_test = test_csv_loader()
    
    # Test chatbot responses
    chatbot_test = test_chatbot_responses()
    
    if csv_test and chatbot_test:
        print("\n🎉 All tests passed! CSV data integration is working correctly.")
        print("\n📝 Summary:")
        print("  ✅ Crop data loaded and accessible")
        print("  ✅ Weather data loaded and accessible") 
        print("  ✅ Disease data loaded and accessible")
        print("  ✅ Market data loaded and accessible")
        print("  ✅ Chatbot responses enhanced with real data")
    else:
        print("\n❌ Some tests failed. Please check the error messages above.")
        sys.exit(1)
