import csv
import os
import random
from datetime import datetime

class CSVDataLoader:
    def __init__(self):
        self.data_dir = 'data'
        self.crop_data = self.load_crop_data()
        self.weather_data = self.load_weather_data()
        self.disease_data = self.load_disease_data()
        self.market_data = self.load_market_data()
    
    def load_crop_data(self):
        """Load crop data from CSV"""
        crop_data = []
        csv_path = os.path.join(self.data_dir, 'crop_data.csv')
        
        if os.path.exists(csv_path):
            with open(csv_path, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    crop_data.append(row)
        return crop_data
    
    def load_weather_data(self):
        """Load weather data from CSV"""
        weather_data = []
        csv_path = os.path.join(self.data_dir, 'weather_data.csv')
        
        if os.path.exists(csv_path):
            with open(csv_path, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    weather_data.append(row)
        return weather_data
    
    def load_disease_data(self):
        """Load disease data from CSV"""
        disease_data = []
        csv_path = os.path.join(self.data_dir, 'disease_data.csv')
        
        if os.path.exists(csv_path):
            with open(csv_path, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    disease_data.append(row)
        return disease_data
    
    def load_market_data(self):
        """Load market data from CSV"""
        market_data = []
        csv_path = os.path.join(self.data_dir, 'market_data.csv')
        
        if os.path.exists(csv_path):
            with open(csv_path, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    market_data.append(row)
        return market_data
    
    def get_crop_recommendations(self, soil_type, rainfall_level, temperature):
        """Get crop recommendations based on conditions"""
        recommendations = []
        
        for crop in self.crop_data:
            # Check soil type compatibility
            if crop['soil_type'] == soil_type:
                # Check rainfall compatibility
                rainfall_min = float(crop['rainfall_min'])
                rainfall_max = float(crop['rainfall_max'])
                
                # Map rainfall level to numeric range
                rainfall_ranges = {
                    'low_rainfall': (0, 50),
                    'medium_rainfall': (50, 100),
                    'high_rainfall': (100, 200)
                }
                
                if rainfall_level in rainfall_ranges:
                    min_rain, max_rain = rainfall_ranges[rainfall_level]
                    if rainfall_min <= max_rain and rainfall_max >= min_rain:
                        # Check temperature compatibility
                        temp_min = float(crop['temperature_min'])
                        temp_max = float(crop['temperature_max'])
                        
                        if temp_min <= temperature <= temp_max:
                            recommendations.append({
                                'crop': crop['crop'],
                                'description': crop['description'],
                                'season': crop['season'],
                                'ph_range': f"{crop['ph_min']}-{crop['ph_max']}"
                            })
        
        return recommendations[:3]  # Return top 3 recommendations
    
    def get_weather_advice(self, month=None):
        """Get weather advice for current or specified month"""
        if not month:
            month = datetime.now().strftime('%B').lower()
        
        for weather in self.weather_data:
            if weather['month'] == month:
                return {
                    'month': weather['month'].title(),
                    'avg_rainfall': weather['avg_rainfall'],
                    'avg_temperature': weather['avg_temperature'],
                    'avg_humidity': weather['avg_humidity'],
                    'season': weather['season'],
                    'recommendations': weather['recommendations']
                }
        
        return None
    
    def get_disease_info(self, disease_name=None, crop_name=None):
        """Get disease information"""
        if disease_name:
            for disease in self.disease_data:
                if disease['disease'].lower() == disease_name.lower():
                    return disease
        
        if crop_name:
            crop_diseases = []
            for disease in self.disease_data:
                if disease['crop'].lower() == crop_name.lower():
                    crop_diseases.append(disease)
            return crop_diseases
        
        return self.disease_data
    
    def get_market_prices(self, crop_name=None):
        """Get market price information"""
        if crop_name:
            for market in self.market_data:
                if market['crop'].lower() == crop_name.lower():
                    return market
        
        return self.market_data
    
    def get_crop_by_name(self, crop_name):
        """Get specific crop information"""
        for crop in self.crop_data:
            if crop['crop'].lower() == crop_name.lower():
                return crop
        return None

# Global instance
csv_loader = CSVDataLoader()
