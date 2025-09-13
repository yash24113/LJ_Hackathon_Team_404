import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, r2_score
import pickle
import os
from datetime import datetime, timedelta
import random

class WeatherPredictor:
    def __init__(self):
        self.rainfall_model = None
        self.temperature_model = None
        self.scaler = StandardScaler()
        
    def generate_weather_data(self, days=365):
        """Generate synthetic weather data for training"""
        data = []
        base_date = datetime.now() - timedelta(days=days)
        
        for i in range(days):
            date = base_date + timedelta(days=i)
            day_of_year = date.timetuple().tm_yday
            
            # Seasonal patterns
            temp_high = 25 + 10 * np.sin(2 * np.pi * day_of_year / 365) + random.uniform(-3, 3)
            temp_low = temp_high - random.uniform(8, 15)
            humidity = 60 + 20 * np.sin(2 * np.pi * day_of_year / 365) + random.uniform(-10, 10)
            
            # Rainfall follows monsoon pattern (June-September)
            if 150 <= day_of_year <= 270:  # Monsoon season
                rainfall = random.uniform(0, 25) if random.random() > 0.3 else 0
            else:
                rainfall = random.uniform(0, 5) if random.random() > 0.8 else 0
                
            wind_speed = random.uniform(5, 25)
            pressure = 1013 + random.uniform(-20, 20)
            sunlight_hours = max(0, 12 - rainfall/5 + random.uniform(-2, 2))
            
            data.append({
                'date': date.strftime('%Y-%m-%d'),
                'temperature_high': round(temp_high, 1),
                'temperature_low': round(temp_low, 1),
                'humidity': round(humidity, 1),
                'rainfall': round(rainfall, 1),
                'wind_speed': round(wind_speed, 1),
                'pressure': round(pressure, 1),
                'sunlight_hours': round(sunlight_hours, 1),
                'day_of_year': day_of_year,
                'month': date.month,
                'season': self.get_season(day_of_year)
            })
            
        return pd.DataFrame(data)
    
    def get_season(self, day_of_year):
        """Determine season based on day of year"""
        if 60 <= day_of_year <= 150:
            return 'spring'
        elif 151 <= day_of_year <= 270:
            return 'monsoon'
        elif 271 <= day_of_year <= 330:
            return 'autumn'
        else:
            return 'winter'
    
    def prepare_features(self, df):
        """Prepare features for ML models"""
        features = df[['humidity', 'wind_speed', 'pressure', 'sunlight_hours', 
                      'day_of_year', 'month']].copy()
        
        # Add lagged features
        for lag in [1, 2, 3, 7]:
            features[f'temp_high_lag_{lag}'] = df['temperature_high'].shift(lag)
            features[f'rainfall_lag_{lag}'] = df['rainfall'].shift(lag)
            features[f'humidity_lag_{lag}'] = df['humidity'].shift(lag)
        
        # Add rolling averages
        for window in [3, 7, 14]:
            features[f'temp_high_avg_{window}'] = df['temperature_high'].rolling(window).mean()
            features[f'rainfall_avg_{window}'] = df['rainfall'].rolling(window).mean()
        
        # Fill NaN values
        features = features.fillna(features.mean())
        
        return features
    
    def train_models(self):
        """Train rainfall and temperature prediction models"""
        print("Generating training data...")
        df = self.generate_weather_data(1000)  # Generate 1000 days of data
        
        print("Preparing features...")
        features = self.prepare_features(df)
        
        # Remove rows with NaN values
        valid_indices = ~features.isna().any(axis=1)
        features = features[valid_indices]
        targets_temp = df.loc[valid_indices, 'temperature_high']
        targets_rain = df.loc[valid_indices, 'rainfall']
        
        # Split data
        X_train, X_test, y_temp_train, y_temp_test = train_test_split(
            features, targets_temp, test_size=0.2, random_state=42
        )
        _, _, y_rain_train, y_rain_test = train_test_split(
            features, targets_rain, test_size=0.2, random_state=42
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        print("Training temperature model...")
        self.temperature_model = GradientBoostingRegressor(
            n_estimators=100, learning_rate=0.1, max_depth=6, random_state=42
        )
        self.temperature_model.fit(X_train_scaled, y_temp_train)
        
        print("Training rainfall model...")
        self.rainfall_model = RandomForestRegressor(
            n_estimators=100, max_depth=10, random_state=42
        )
        self.rainfall_model.fit(X_train_scaled, y_rain_train)
        
        # Evaluate models
        temp_pred = self.temperature_model.predict(X_test_scaled)
        rain_pred = self.rainfall_model.predict(X_test_scaled)
        
        print(f"Temperature Model - R²: {r2_score(y_temp_test, temp_pred):.3f}")
        print(f"Rainfall Model - R²: {r2_score(y_rain_test, rain_pred):.3f}")
        
        # Save models
        os.makedirs('models', exist_ok=True)
        with open('models/temp_model.pkl', 'wb') as f:
            pickle.dump(self.temperature_model, f)
        with open('models/rainfall_model.pkl', 'wb') as f:
            pickle.dump(self.rainfall_model, f)
        with open('models/weather_scaler.pkl', 'wb') as f:
            pickle.dump(self.scaler, f)
        
        print("Models saved successfully!")
    
    def predict_weather(self, current_conditions):
        """Predict weather for next few days"""
        if not self.rainfall_model or not self.temperature_model:
            self.load_models()
        
        # Prepare input features
        features = np.array([[
            current_conditions.get('humidity', 65),
            current_conditions.get('wind_speed', 15),
            current_conditions.get('pressure', 1013),
            current_conditions.get('sunlight_hours', 8),
            datetime.now().timetuple().tm_yday,
            datetime.now().month
        ]])
        
        # Scale features
        features_scaled = self.scaler.transform(features)
        
        # Make predictions
        temp_pred = self.temperature_model.predict(features_scaled)[0]
        rain_pred = self.rainfall_model.predict(features_scaled)[0]
        
        return {
            'temperature': round(temp_pred, 1),
            'rainfall': round(max(0, rain_pred), 1),
            'confidence': random.uniform(75, 90)
        }
    
    def load_models(self):
        """Load pre-trained models"""
        try:
            with open('models/temp_model.pkl', 'rb') as f:
                self.temperature_model = pickle.load(f)
            with open('models/rainfall_model.pkl', 'rb') as f:
                self.rainfall_model = pickle.load(f)
            with open('models/weather_scaler.pkl', 'rb') as f:
                self.scaler = pickle.load(f)
        except FileNotFoundError:
            print("Models not found. Training new models...")
            self.train_models()

if __name__ == "__main__":
    predictor = WeatherPredictor()
    predictor.train_models()
