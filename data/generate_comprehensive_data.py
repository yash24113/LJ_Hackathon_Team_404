import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import json

def generate_soil_data():
    """Generate comprehensive soil data for 10 different soil types"""
    soil_types = [
        'alluvial', 'black', 'red', 'laterite', 'mountain', 
        'desert', 'peaty', 'clay', 'sandy', 'loamy'
    ]
    
    soil_data = []
    for soil_type in soil_types:
        for _ in range(100):  # 100 samples per soil type
            if soil_type == 'alluvial':
                ph = random.uniform(6.5, 8.5)
                nitrogen = random.uniform(0.5, 1.2)
                phosphorus = random.uniform(0.3, 0.8)
                potassium = random.uniform(0.4, 1.0)
                organic_matter = random.uniform(1.5, 3.5)
            elif soil_type == 'black':
                ph = random.uniform(7.0, 8.5)
                nitrogen = random.uniform(0.4, 1.0)
                phosphorus = random.uniform(0.2, 0.6)
                potassium = random.uniform(0.3, 0.8)
                organic_matter = random.uniform(1.0, 2.5)
            elif soil_type == 'red':
                ph = random.uniform(5.5, 7.5)
                nitrogen = random.uniform(0.3, 0.8)
                phosphorus = random.uniform(0.1, 0.5)
                potassium = random.uniform(0.2, 0.6)
                organic_matter = random.uniform(0.5, 2.0)
            elif soil_type == 'laterite':
                ph = random.uniform(4.5, 6.5)
                nitrogen = random.uniform(0.2, 0.6)
                phosphorus = random.uniform(0.1, 0.4)
                potassium = random.uniform(0.1, 0.5)
                organic_matter = random.uniform(0.3, 1.5)
            elif soil_type == 'mountain':
                ph = random.uniform(5.0, 7.0)
                nitrogen = random.uniform(0.4, 1.1)
                phosphorus = random.uniform(0.2, 0.7)
                potassium = random.uniform(0.3, 0.9)
                organic_matter = random.uniform(1.0, 3.0)
            elif soil_type == 'desert':
                ph = random.uniform(7.5, 9.0)
                nitrogen = random.uniform(0.1, 0.4)
                phosphorus = random.uniform(0.1, 0.3)
                potassium = random.uniform(0.2, 0.6)
                organic_matter = random.uniform(0.1, 0.8)
            elif soil_type == 'peaty':
                ph = random.uniform(4.0, 6.0)
                nitrogen = random.uniform(0.8, 2.0)
                phosphorus = random.uniform(0.3, 0.8)
                potassium = random.uniform(0.4, 1.2)
                organic_matter = random.uniform(3.0, 8.0)
            elif soil_type == 'clay':
                ph = random.uniform(6.0, 8.0)
                nitrogen = random.uniform(0.3, 0.9)
                phosphorus = random.uniform(0.2, 0.7)
                potassium = random.uniform(0.3, 0.8)
                organic_matter = random.uniform(0.8, 2.5)
            elif soil_type == 'sandy':
                ph = random.uniform(6.5, 8.5)
                nitrogen = random.uniform(0.2, 0.6)
                phosphorus = random.uniform(0.1, 0.4)
                potassium = random.uniform(0.2, 0.7)
                organic_matter = random.uniform(0.3, 1.5)
            else:  # loamy
                ph = random.uniform(6.0, 7.5)
                nitrogen = random.uniform(0.4, 1.0)
                phosphorus = random.uniform(0.2, 0.6)
                potassium = random.uniform(0.3, 0.8)
                organic_matter = random.uniform(1.0, 2.8)
            
            soil_data.append({
                'soil_type': soil_type,
                'ph': round(ph, 2),
                'nitrogen': round(nitrogen, 2),
                'phosphorus': round(phosphorus, 2),
                'potassium': round(potassium, 2),
                'organic_matter': round(organic_matter, 2),
                'moisture': round(random.uniform(10, 40), 2),
                'temperature': round(random.uniform(15, 35), 2)
            })
    
    return pd.DataFrame(soil_data)

def generate_weather_data():
    """Generate comprehensive weather data for past 5 years"""
    weather_data = []
    start_date = datetime.now() - timedelta(days=5*365)
    
    for i in range(5*365):
        current_date = start_date + timedelta(days=i)
        month = current_date.month
        
        # Seasonal variations
        if month in [12, 1, 2]:  # Winter
            base_temp = 15
            rainfall_prob = 0.1
        elif month in [3, 4, 5]:  # Summer
            base_temp = 35
            rainfall_prob = 0.05
        elif month in [6, 7, 8, 9]:  # Monsoon
            base_temp = 28
            rainfall_prob = 0.4
        else:  # Post-monsoon
            base_temp = 25
            rainfall_prob = 0.2
        
        # Add random variations
        temp_high = base_temp + random.uniform(-5, 10)
        temp_low = temp_high - random.uniform(8, 15)
        temp_avg = (temp_high + temp_low) / 2
        
        humidity = random.uniform(30, 90)
        wind_speed = random.uniform(5, 25)
        sunlight_hours = random.uniform(6, 12)
        
        # Rainfall calculation
        rainfall = 0
        if random.random() < rainfall_prob:
            if month in [6, 7, 8, 9]:  # Heavy monsoon
                rainfall = random.uniform(10, 50)
            else:
                rainfall = random.uniform(1, 15)
        
        weather_data.append({
            'date': current_date.strftime('%Y-%m-%d'),
            'temperature_high': round(temp_high, 2),
            'temperature_low': round(temp_low, 2),
            'temperature_avg': round(temp_avg, 2),
            'humidity': round(humidity, 2),
            'rainfall': round(rainfall, 2),
            'wind_speed': round(wind_speed, 2),
            'sunlight_hours': round(sunlight_hours, 2),
            'pressure': round(random.uniform(1000, 1020), 2)
        })
    
    return pd.DataFrame(weather_data)

def generate_crop_data():
    """Generate comprehensive crop data with soil compatibility"""
    crops = [
        'rice', 'wheat', 'maize', 'cotton', 'sugarcane', 'jute', 'groundnut',
        'soybean', 'mustard', 'sunflower', 'potato', 'onion', 'tomato',
        'brinjal', 'chilli', 'cabbage', 'cauliflower', 'okra', 'cucumber',
        'watermelon', 'mango', 'banana', 'citrus', 'grapes', 'pomegranate'
    ]
    
    soil_types = [
        'alluvial', 'black', 'red', 'laterite', 'mountain', 
        'desert', 'peaty', 'clay', 'sandy', 'loamy'
    ]
    
    crop_data = []
    
    # Define crop-soil compatibility
    crop_soil_compatibility = {
        'rice': ['alluvial', 'clay', 'peaty'],
        'wheat': ['alluvial', 'loamy', 'clay'],
        'maize': ['alluvial', 'loamy', 'sandy'],
        'cotton': ['black', 'alluvial', 'loamy'],
        'sugarcane': ['alluvial', 'black', 'loamy'],
        'jute': ['alluvial', 'clay'],
        'groundnut': ['sandy', 'loamy', 'red'],
        'soybean': ['alluvial', 'loamy', 'black'],
        'mustard': ['alluvial', 'loamy', 'sandy'],
        'sunflower': ['sandy', 'loamy', 'red'],
        'potato': ['loamy', 'sandy', 'alluvial'],
        'onion': ['sandy', 'loamy', 'alluvial'],
        'tomato': ['loamy', 'sandy', 'alluvial'],
        'brinjal': ['loamy', 'alluvial', 'clay'],
        'chilli': ['sandy', 'loamy', 'red'],
        'cabbage': ['loamy', 'alluvial', 'clay'],
        'cauliflower': ['loamy', 'alluvial', 'clay'],
        'okra': ['sandy', 'loamy', 'alluvial'],
        'cucumber': ['sandy', 'loamy', 'alluvial'],
        'watermelon': ['sandy', 'loamy'],
        'mango': ['alluvial', 'loamy', 'red'],
        'banana': ['alluvial', 'clay', 'peaty'],
        'citrus': ['sandy', 'loamy', 'red'],
        'grapes': ['sandy', 'loamy', 'red'],
        'pomegranate': ['sandy', 'loamy', 'red']
    }
    
    for crop in crops:
        for soil_type in soil_types:
            if soil_type in crop_soil_compatibility.get(crop, []):
                # High compatibility
                yield_factor = random.uniform(0.8, 1.2)
                water_needs = random.uniform(500, 1200)
                growth_days = random.randint(90, 180)
                market_price = random.uniform(20, 100)
            else:
                # Low compatibility
                yield_factor = random.uniform(0.3, 0.7)
                water_needs = random.uniform(300, 1000)
                growth_days = random.randint(120, 200)
                market_price = random.uniform(15, 80)
            
            crop_data.append({
                'crop_name': crop,
                'soil_type': soil_type,
                'yield_factor': round(yield_factor, 2),
                'water_needs_mm': round(water_needs, 2),
                'growth_days': growth_days,
                'market_price_per_kg': round(market_price, 2),
                'season': random.choice(['kharif', 'rabi', 'zaid', 'all_season']),
                'fertilizer_needs': random.choice(['low', 'medium', 'high']),
                'pest_resistance': random.choice(['low', 'medium', 'high'])
            })
    
    return pd.DataFrame(crop_data)

def generate_disease_data():
    """Generate plant disease data"""
    diseases = [
        'bacterial_blight', 'rust', 'powdery_mildew', 'leaf_spot', 'root_rot',
        'wilt', 'mosaic_virus', 'anthracnose', 'blight', 'scab'
    ]
    
    crops = [
        'rice', 'wheat', 'maize', 'cotton', 'sugarcane', 'jute', 'groundnut',
        'soybean', 'mustard', 'sunflower', 'potato', 'onion', 'tomato',
        'brinjal', 'chilli', 'cabbage', 'cauliflower', 'okra', 'cucumber'
    ]
    
    disease_data = []
    
    for disease in diseases:
        for crop in crops:
            disease_data.append({
                'disease_name': disease,
                'crop_name': crop,
                'symptoms': f"Symptoms of {disease} in {crop}",
                'treatment': f"Treatment for {disease} in {crop}",
                'prevention': f"Prevention methods for {disease} in {crop}",
                'severity': random.choice(['low', 'medium', 'high']),
                'season': random.choice(['monsoon', 'winter', 'summer', 'all_season'])
            })
    
    return pd.DataFrame(disease_data)

if __name__ == "__main__":
    print("Generating comprehensive farming data...")
    
    # Generate all datasets
    soil_df = generate_soil_data()
    weather_df = generate_weather_data()
    crop_df = generate_crop_data()
    disease_df = generate_disease_data()
    
    # Save to CSV files
    soil_df.to_csv('data/soil_data.csv', index=False)
    weather_df.to_csv('data/weather_data.csv', index=False)
    crop_df.to_csv('data/crop_data.csv', index=False)
    disease_df.to_csv('data/disease_data.csv', index=False)
    
    print(f"Soil data: {len(soil_df)} records")
    print(f"Weather data: {len(weather_df)} records")
    print(f"Crop data: {len(crop_df)} records")
    print(f"Disease data: {len(disease_df)} records")
    print("Data generation completed!")
