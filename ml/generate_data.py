#!/usr/bin/env python3
"""
Smart AI Farming Assistant - Data Generation Script
Generates comprehensive agricultural datasets for training ML models
"""

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

def generate_weather_data(num_records=10000):
    """Generate synthetic weather data for training"""
    print("Generating weather data...")
    
    data = []
    base_date = datetime(2020, 1, 1)
    
    for i in range(num_records):
        # Generate realistic weather patterns
        date = base_date + timedelta(days=i)
        month = date.month
        
        # Seasonal patterns
        if month in [12, 1, 2]:  # Winter
            base_temp = np.random.normal(15, 5)
            base_rainfall = np.random.exponential(2)
        elif month in [3, 4, 5]:  # Spring
            base_temp = np.random.normal(25, 4)
            base_rainfall = np.random.exponential(3)
        elif month in [6, 7, 8, 9]:  # Monsoon
            base_temp = np.random.normal(28, 3)
            base_rainfall = np.random.exponential(8)
        else:  # Autumn
            base_temp = np.random.normal(22, 4)
            base_rainfall = np.random.exponential(2)
        
        # Add some randomness
        temperature = max(0, min(45, base_temp + np.random.normal(0, 3)))
        rainfall = max(0, base_rainfall + np.random.normal(0, 2))
        humidity = np.random.normal(60, 15)
        humidity = max(20, min(100, humidity))
        wind_speed = np.random.exponential(5)
        wind_speed = min(30, wind_speed)
        pressure = np.random.normal(1013, 10)
        
        data.append({
            'date': date.strftime('%Y-%m-%d'),
            'temperature': round(temperature, 1),
            'rainfall': round(rainfall, 1),
            'humidity': round(humidity, 1),
            'wind_speed': round(wind_speed, 1),
            'pressure': round(pressure, 1),
            'month': month,
            'season': get_season(month)
        })
    
    df = pd.DataFrame(data)
    df.to_csv('data/weather_data.csv', index=False)
    print(f"Generated {len(df)} weather records")
    return df

def generate_soil_data(num_records=5000):
    """Generate synthetic soil data"""
    print("Generating soil data...")
    
    data = []
    soil_types = ['clay', 'sandy', 'loamy', 'silty', 'peaty', 'chalky']
    
    for i in range(num_records):
        soil_type = random.choice(soil_types)
        
        # Soil properties based on type
        if soil_type == 'clay':
            ph = np.random.normal(6.5, 0.5)
            organic_matter = np.random.normal(3.5, 1.0)
            nitrogen = np.random.normal(120, 30)
            phosphorus = np.random.normal(25, 8)
            potassium = np.random.normal(200, 50)
            moisture = np.random.normal(35, 8)
        elif soil_type == 'sandy':
            ph = np.random.normal(6.8, 0.6)
            organic_matter = np.random.normal(1.5, 0.5)
            nitrogen = np.random.normal(80, 20)
            phosphorus = np.random.normal(15, 5)
            potassium = np.random.normal(120, 30)
            moisture = np.random.normal(15, 5)
        elif soil_type == 'loamy':
            ph = np.random.normal(6.7, 0.4)
            organic_matter = np.random.normal(2.8, 0.8)
            nitrogen = np.random.normal(100, 25)
            phosphorus = np.random.normal(20, 6)
            potassium = np.random.normal(160, 40)
            moisture = np.random.normal(25, 6)
        else:
            ph = np.random.normal(6.6, 0.5)
            organic_matter = np.random.normal(2.2, 0.7)
            nitrogen = np.random.normal(90, 22)
            phosphorus = np.random.normal(18, 5)
            potassium = np.random.normal(140, 35)
            moisture = np.random.normal(22, 6)
        
        # Ensure realistic ranges
        ph = max(4.0, min(9.0, ph))
        organic_matter = max(0.5, min(8.0, organic_matter))
        nitrogen = max(20, min(300, nitrogen))
        phosphorus = max(5, min(80, phosphorus))
        potassium = max(50, min(500, potassium))
        moisture = max(5, min(60, moisture))
        
        data.append({
            'soil_type': soil_type,
            'ph': round(ph, 1),
            'organic_matter': round(organic_matter, 1),
            'nitrogen': round(nitrogen, 1),
            'phosphorus': round(phosphorus, 1),
            'potassium': round(potassium, 1),
            'moisture': round(moisture, 1),
            'location_id': f"LOC_{i:04d}"
        })
    
    df = pd.DataFrame(data)
    df.to_csv('data/soil_data.csv', index=False)
    print(f"Generated {len(df)} soil records")
    return df

def generate_crop_data(num_records=8000):
    """Generate synthetic crop data with recommendations"""
    print("Generating crop data...")
    
    data = []
    crops = [
        'wheat', 'rice', 'maize', 'sugarcane', 'cotton', 'soybean', 
        'groundnut', 'mustard', 'potato', 'onion', 'tomato', 'chili',
        'banana', 'mango', 'coconut', 'cashew', 'millet', 'sorghum'
    ]
    
    soil_types = ['clay', 'sandy', 'loamy', 'silty', 'peaty', 'chalky']
    seasons = ['kharif', 'rabi', 'zaid']
    
    for i in range(num_records):
        crop = random.choice(crops)
        soil_type = random.choice(soil_types)
        season = random.choice(seasons)
        
        # Generate environmental conditions
        temperature = np.random.normal(25, 8)
        rainfall = np.random.exponential(5)
        humidity = np.random.normal(65, 15)
        ph = np.random.normal(6.5, 0.8)
        
        # Ensure realistic ranges
        temperature = max(5, min(45, temperature))
        rainfall = max(0, min(50, rainfall))
        humidity = max(20, min(100, humidity))
        ph = max(4.0, min(9.0, ph))
        
        # Calculate suitability score (0-100)
        suitability = calculate_crop_suitability(crop, soil_type, temperature, rainfall, humidity, ph)
        
        # Generate yield prediction
        base_yield = get_base_yield(crop)
        yield_factor = suitability / 100
        predicted_yield = base_yield * yield_factor * np.random.uniform(0.8, 1.2)
        
        data.append({
            'crop': crop,
            'soil_type': soil_type,
            'season': season,
            'temperature': round(temperature, 1),
            'rainfall': round(rainfall, 1),
            'humidity': round(humidity, 1),
            'ph': round(ph, 1),
            'suitability_score': round(suitability, 1),
            'predicted_yield': round(predicted_yield, 1),
            'recommended': 'yes' if suitability > 70 else 'no'
        })
    
    df = pd.DataFrame(data)
    df.to_csv('data/crop_data.csv', index=False)
    print(f"Generated {len(df)} crop records")
    return df

def calculate_crop_suitability(crop, soil_type, temperature, rainfall, humidity, ph):
    """Calculate crop suitability based on conditions"""
    score = 50  # Base score
    
    # Crop-specific preferences
    crop_preferences = {
        'wheat': {'temp': (15, 25), 'rain': (30, 60), 'soil': ['loamy', 'clay'], 'ph': (6.0, 7.5)},
        'rice': {'temp': (20, 35), 'rain': (100, 200), 'soil': ['clay', 'loamy'], 'ph': (5.5, 7.0)},
        'maize': {'temp': (18, 27), 'rain': (50, 100), 'soil': ['loamy', 'sandy'], 'ph': (6.0, 7.0)},
        'sugarcane': {'temp': (20, 30), 'rain': (100, 150), 'soil': ['loamy', 'clay'], 'ph': (6.0, 7.5)},
        'cotton': {'temp': (21, 30), 'rain': (50, 100), 'soil': ['sandy', 'loamy'], 'ph': (5.8, 8.0)},
        'soybean': {'temp': (20, 30), 'rain': (60, 100), 'soil': ['loamy', 'clay'], 'ph': (6.0, 7.0)},
        'groundnut': {'temp': (20, 30), 'rain': (50, 80), 'soil': ['sandy', 'loamy'], 'ph': (6.0, 7.0)},
        'mustard': {'temp': (10, 25), 'rain': (30, 60), 'soil': ['loamy', 'clay'], 'ph': (6.0, 7.5)},
        'potato': {'temp': (15, 20), 'rain': (40, 80), 'soil': ['loamy', 'sandy'], 'ph': (4.8, 5.5)},
        'onion': {'temp': (13, 24), 'rain': (30, 60), 'soil': ['loamy', 'sandy'], 'ph': (6.0, 7.0)},
        'tomato': {'temp': (18, 25), 'rain': (40, 80), 'soil': ['loamy', 'sandy'], 'ph': (6.0, 6.8)},
        'chili': {'temp': (20, 30), 'rain': (40, 80), 'soil': ['loamy', 'sandy'], 'ph': (6.0, 7.0)},
        'banana': {'temp': (20, 35), 'rain': (100, 200), 'soil': ['loamy', 'clay'], 'ph': (6.0, 7.5)},
        'mango': {'temp': (20, 35), 'rain': (50, 150), 'soil': ['loamy', 'sandy'], 'ph': (6.0, 7.5)},
        'coconut': {'temp': (20, 35), 'rain': (100, 200), 'soil': ['sandy', 'loamy'], 'ph': (5.0, 8.0)},
        'cashew': {'temp': (20, 35), 'rain': (50, 150), 'soil': ['sandy', 'loamy'], 'ph': (5.5, 7.5)},
        'millet': {'temp': (20, 35), 'rain': (20, 60), 'soil': ['sandy', 'loamy'], 'ph': (6.0, 7.5)},
        'sorghum': {'temp': (20, 35), 'rain': (30, 80), 'soil': ['sandy', 'loamy'], 'ph': (6.0, 7.5)}
    }
    
    if crop in crop_preferences:
        prefs = crop_preferences[crop]
        
        # Temperature scoring
        temp_min, temp_max = prefs['temp']
        if temp_min <= temperature <= temp_max:
            score += 15
        else:
            score -= min(15, abs(temperature - (temp_min + temp_max) / 2) * 2)
        
        # Rainfall scoring
        rain_min, rain_max = prefs['rain']
        if rain_min <= rainfall <= rain_max:
            score += 15
        else:
            score -= min(15, abs(rainfall - (rain_min + rain_max) / 2) / 5)
        
        # Soil type scoring
        if soil_type in prefs['soil']:
            score += 10
        else:
            score -= 5
        
        # pH scoring
        ph_min, ph_max = prefs['ph']
        if ph_min <= ph <= ph_max:
            score += 10
        else:
            score -= min(10, abs(ph - (ph_min + ph_max) / 2) * 5)
    
    return max(0, min(100, score))

def get_base_yield(crop):
    """Get base yield for different crops (quintals per hectare)"""
    base_yields = {
        'wheat': 35, 'rice': 25, 'maize': 30, 'sugarcane': 700, 'cotton': 15,
        'soybean': 20, 'groundnut': 18, 'mustard': 12, 'potato': 200, 'onion': 150,
        'tomato': 300, 'chili': 100, 'banana': 400, 'mango': 80, 'coconut': 60,
        'cashew': 8, 'millet': 12, 'sorghum': 15
    }
    return base_yields.get(crop, 20)

def get_season(month):
    """Get season based on month"""
    if month in [12, 1, 2]:
        return 'winter'
    elif month in [3, 4, 5]:
        return 'spring'
    elif month in [6, 7, 8, 9]:
        return 'monsoon'
    else:
        return 'autumn'

def generate_disease_data(num_records=3000):
    """Generate synthetic plant disease data"""
    print("Generating disease data...")
    
    data = []
    diseases = [
        'rust', 'blight', 'powdery_mildew', 'downy_mildew', 'anthracnose',
        'bacterial_spot', 'leaf_spot', 'root_rot', 'wilt', 'mosaic_virus'
    ]
    
    crops = [
        'wheat', 'rice', 'maize', 'cotton', 'soybean', 'potato', 'tomato',
        'chili', 'banana', 'mango', 'onion', 'groundnut', 'mustard'
    ]
    
    for i in range(num_records):
        disease = random.choice(diseases)
        crop = random.choice(crops)
        
        # Generate environmental conditions that favor disease
        temperature = np.random.normal(25, 5)
        humidity = np.random.normal(75, 10)  # Higher humidity favors diseases
        rainfall = np.random.exponential(3)
        
        # Disease-specific conditions
        if disease in ['rust', 'powdery_mildew']:
            humidity = np.random.normal(80, 8)
            temperature = np.random.normal(22, 3)
        elif disease in ['blight', 'downy_mildew']:
            humidity = np.random.normal(85, 5)
            rainfall = np.random.exponential(5)
        elif disease in ['wilt', 'root_rot']:
            humidity = np.random.normal(70, 8)
            rainfall = np.random.exponential(6)
        
        # Calculate disease severity (0-100)
        severity = calculate_disease_severity(disease, temperature, humidity, rainfall)
        
        # Generate symptoms
        symptoms = get_disease_symptoms(disease)
        
        data.append({
            'disease': disease,
            'crop': crop,
            'temperature': round(temperature, 1),
            'humidity': round(humidity, 1),
            'rainfall': round(rainfall, 1),
            'severity': round(severity, 1),
            'symptoms': symptoms,
            'treatment': get_disease_treatment(disease),
            'prevention': get_disease_prevention(disease)
        })
    
    df = pd.DataFrame(data)
    df.to_csv('data/disease_data.csv', index=False)
    print(f"Generated {len(df)} disease records")
    return df

def calculate_disease_severity(disease, temperature, humidity, rainfall):
    """Calculate disease severity based on conditions"""
    severity = 20  # Base severity
    
    # Temperature factor
    if 20 <= temperature <= 30:
        severity += 20
    elif 15 <= temperature <= 35:
        severity += 10
    
    # Humidity factor
    if humidity > 80:
        severity += 25
    elif humidity > 70:
        severity += 15
    elif humidity > 60:
        severity += 5
    
    # Rainfall factor
    if rainfall > 5:
        severity += 15
    elif rainfall > 2:
        severity += 10
    
    # Disease-specific factors
    if disease in ['rust', 'powdery_mildew'] and humidity > 75:
        severity += 10
    elif disease in ['blight', 'downy_mildew'] and rainfall > 3:
        severity += 15
    elif disease in ['wilt', 'root_rot'] and rainfall > 4:
        severity += 20
    
    return max(0, min(100, severity))

def get_disease_symptoms(disease):
    """Get symptoms for different diseases"""
    symptoms_map = {
        'rust': 'Orange or brown spots on leaves, yellowing',
        'blight': 'Dark spots on leaves and stems, wilting',
        'powdery_mildew': 'White powdery coating on leaves',
        'downy_mildew': 'Yellow spots on upper leaves, white growth underneath',
        'anthracnose': 'Dark, sunken lesions on fruits and leaves',
        'bacterial_spot': 'Small, dark spots with yellow halos',
        'leaf_spot': 'Circular brown spots on leaves',
        'root_rot': 'Wilting, yellowing, stunted growth',
        'wilt': 'Sudden wilting, yellowing, plant death',
        'mosaic_virus': 'Mottled yellow and green patterns on leaves'
    }
    return symptoms_map.get(disease, 'General plant health issues')

def get_disease_treatment(disease):
    """Get treatment recommendations for diseases"""
    treatments = {
        'rust': 'Apply fungicide, remove infected leaves, improve air circulation',
        'blight': 'Copper-based fungicide, remove infected parts, avoid overhead watering',
        'powdery_mildew': 'Sulfur-based fungicide, improve air circulation, reduce humidity',
        'downy_mildew': 'Copper fungicide, improve drainage, reduce humidity',
        'anthracnose': 'Fungicide treatment, remove infected plant parts, improve sanitation',
        'bacterial_spot': 'Copper-based bactericide, remove infected parts, avoid overhead watering',
        'leaf_spot': 'Fungicide treatment, remove infected leaves, improve air circulation',
        'root_rot': 'Improve drainage, reduce watering, apply fungicide to soil',
        'wilt': 'Remove infected plants, improve soil drainage, use resistant varieties',
        'mosaic_virus': 'Remove infected plants, control aphids, use virus-free seeds'
    }
    return treatments.get(disease, 'Consult agricultural expert for specific treatment')

def get_disease_prevention(disease):
    """Get prevention measures for diseases"""
    preventions = {
        'rust': 'Crop rotation, resistant varieties, proper spacing, good air circulation',
        'blight': 'Avoid overhead watering, crop rotation, resistant varieties, proper spacing',
        'powdery_mildew': 'Good air circulation, proper spacing, resistant varieties, avoid overcrowding',
        'downy_mildew': 'Improve drainage, avoid overhead watering, resistant varieties',
        'anthracnose': 'Crop rotation, proper sanitation, resistant varieties, avoid plant stress',
        'bacterial_spot': 'Avoid overhead watering, proper spacing, resistant varieties',
        'leaf_spot': 'Good air circulation, proper spacing, avoid overhead watering',
        'root_rot': 'Improve soil drainage, avoid overwatering, use well-draining soil',
        'wilt': 'Use resistant varieties, improve soil drainage, avoid plant stress',
        'mosaic_virus': 'Use virus-free seeds, control aphids, remove weeds, resistant varieties'
    }
    return preventions.get(disease, 'Maintain good plant health and hygiene practices')

def main():
    """Main function to generate all datasets"""
    print("Smart AI Farming Assistant - Data Generation")
    print("=" * 50)
    
    # Create data directory if it doesn't exist
    os.makedirs('data', exist_ok=True)
    
    # Generate all datasets
    weather_df = generate_weather_data(10000)
    soil_df = generate_soil_data(5000)
    crop_df = generate_crop_data(8000)
    disease_df = generate_disease_data(3000)
    
    print("\nData generation completed!")
    print(f"Weather data: {len(weather_df)} records")
    print(f"Soil data: {len(soil_df)} records")
    print(f"Crop data: {len(crop_df)} records")
    print(f"Disease data: {len(disease_df)} records")
    
    # Create a summary file
    summary = {
        'generation_date': datetime.now().isoformat(),
        'total_records': len(weather_df) + len(soil_df) + len(crop_df) + len(disease_df),
        'datasets': {
            'weather': len(weather_df),
            'soil': len(soil_df),
            'crop': len(crop_df),
            'disease': len(disease_df)
        }
    }
    
    import json
    with open('data/generation_summary.json', 'w') as f:
        json.dump(summary, f, indent=2)
    
    print(f"\nSummary saved to data/generation_summary.json")

if __name__ == "__main__":
    main()
