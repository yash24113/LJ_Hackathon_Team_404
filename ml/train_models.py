#!/usr/bin/env python3
"""
Smart AI Farming Assistant - ML Model Training Script
Trains models for weather prediction, crop recommendation, and disease detection
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import mean_squared_error, r2_score, accuracy_score, classification_report
import joblib
import os
import warnings
warnings.filterwarnings('ignore')

def train_weather_model():
    """Train weather prediction model"""
    print("Training weather prediction model...")
    
    # Load weather data
    df = pd.read_csv('data/weather_data.csv')
    
    # Prepare features and target
    features = ['month', 'temperature', 'humidity', 'wind_speed', 'pressure']
    X = df[features]
    y_rainfall = df['rainfall']
    y_temperature = df['temperature']
    
    # Split data
    X_train, X_test, y_rain_train, y_rain_test = train_test_split(
        X, y_rainfall, test_size=0.2, random_state=42
    )
    _, _, y_temp_train, y_temp_test = train_test_split(
        X, y_temperature, test_size=0.2, random_state=42
    )
    
    # Train rainfall prediction model
    rainfall_model = RandomForestRegressor(n_estimators=100, random_state=42)
    rainfall_model.fit(X_train, y_rain_train)
    
    # Train temperature prediction model
    temp_model = RandomForestRegressor(n_estimators=100, random_state=42)
    temp_model.fit(X_train, y_temp_train)
    
    # Evaluate models
    rain_pred = rainfall_model.predict(X_test)
    temp_pred = temp_model.predict(X_test)
    
    rain_mse = mean_squared_error(y_rain_test, rain_pred)
    rain_r2 = r2_score(y_rain_test, rain_pred)
    temp_mse = mean_squared_error(y_temp_test, temp_pred)
    temp_r2 = r2_score(y_temp_test, temp_pred)
    
    print(f"Rainfall Model - MSE: {rain_mse:.2f}, R²: {rain_r2:.2f}")
    print(f"Temperature Model - MSE: {temp_mse:.2f}, R²: {temp_r2:.2f}")
    
    # Save models
    os.makedirs('models', exist_ok=True)
    joblib.dump(rainfall_model, 'models/rainfall_model.pkl')
    joblib.dump(temp_model, 'models/temp_model.pkl')
    
    return rainfall_model, temp_model

def train_crop_model():
    """Train crop recommendation model"""
    print("Training crop recommendation model...")
    
    # Load crop data
    df = pd.read_csv('data/crop_data.csv')
    
    # Encode categorical variables
    le_soil = LabelEncoder()
    le_crop = LabelEncoder()
    le_season = LabelEncoder()
    
    df['soil_type_encoded'] = le_soil.fit_transform(df['soil_type'])
    df['crop_encoded'] = le_crop.fit_transform(df['crop'])
    df['season_encoded'] = le_season.fit_transform(df['season'])
    
    # Prepare features and target
    features = ['soil_type_encoded', 'season_encoded', 'temperature', 'rainfall', 'humidity', 'ph']
    X = df[features]
    y = df['crop_encoded']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Train model
    crop_model = RandomForestClassifier(n_estimators=100, random_state=42)
    crop_model.fit(X_train, y_train)
    
    # Evaluate model
    y_pred = crop_model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"Crop Model - Accuracy: {accuracy:.2f}")
    
    # Save model and encoders
    joblib.dump(crop_model, 'models/crop_model.pkl')
    joblib.dump(le_soil, 'models/soil_encoder.pkl')
    joblib.dump(le_crop, 'models/crop_encoder.pkl')
    joblib.dump(le_season, 'models/season_encoder.pkl')
    
    return crop_model, le_soil, le_crop, le_season

def train_disease_model():
    """Train disease detection model"""
    print("Training disease detection model...")
    
    # Load disease data
    df = pd.read_csv('data/disease_data.csv')
    
    # Encode categorical variables
    le_disease = LabelEncoder()
    le_crop = LabelEncoder()
    
    df['disease_encoded'] = le_disease.fit_transform(df['disease'])
    df['crop_encoded'] = le_crop.fit_transform(df['crop'])
    
    # Prepare features and target
    features = ['crop_encoded', 'temperature', 'humidity', 'rainfall']
    X = df[features]
    y = df['disease_encoded']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Train model
    disease_model = RandomForestClassifier(n_estimators=100, random_state=42)
    disease_model.fit(X_train, y_train)
    
    # Evaluate model
    y_pred = disease_model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"Disease Model - Accuracy: {accuracy:.2f}")
    
    # Save model and encoders
    joblib.dump(disease_model, 'models/disease_model.pkl')
    joblib.dump(le_disease, 'models/disease_encoder.pkl')
    joblib.dump(le_crop, 'models/disease_crop_encoder.pkl')
    
    return disease_model, le_disease, le_crop

def create_model_info():
    """Create model information file"""
    model_info = {
        'models': {
            'rainfall_model': {
                'type': 'RandomForestRegressor',
                'features': ['month', 'temperature', 'humidity', 'wind_speed', 'pressure'],
                'target': 'rainfall',
                'description': 'Predicts rainfall based on weather conditions'
            },
            'temp_model': {
                'type': 'RandomForestRegressor',
                'features': ['month', 'temperature', 'humidity', 'wind_speed', 'pressure'],
                'target': 'temperature',
                'description': 'Predicts temperature based on weather conditions'
            },
            'crop_model': {
                'type': 'RandomForestClassifier',
                'features': ['soil_type', 'season', 'temperature', 'rainfall', 'humidity', 'ph'],
                'target': 'crop',
                'description': 'Recommends crops based on soil and weather conditions'
            },
            'disease_model': {
                'type': 'RandomForestClassifier',
                'features': ['crop', 'temperature', 'humidity', 'rainfall'],
                'target': 'disease',
                'description': 'Detects plant diseases based on environmental conditions'
            }
        },
        'encoders': {
            'soil_encoder': 'Encodes soil types',
            'crop_encoder': 'Encodes crop names',
            'season_encoder': 'Encodes seasons',
            'disease_encoder': 'Encodes disease names',
            'disease_crop_encoder': 'Encodes crops for disease detection'
        },
        'training_date': pd.Timestamp.now().isoformat(),
        'data_sources': [
            'weather_data.csv',
            'crop_data.csv',
            'disease_data.csv'
        ]
    }
    
    import json
    with open('models/model_info.json', 'w') as f:
        json.dump(model_info, f, indent=2)
    
    print("Model information saved to models/model_info.json")

def main():
    """Main training function"""
    print("Smart AI Farming Assistant - Model Training")
    print("=" * 50)
    
    # Check if data files exist
    required_files = [
        'data/weather_data.csv',
        'data/crop_data.csv',
        'data/disease_data.csv'
    ]
    
    for file in required_files:
        if not os.path.exists(file):
            print(f"Error: {file} not found. Please run generate_data.py first.")
            return
    
    # Train all models
    try:
        rainfall_model, temp_model = train_weather_model()
        crop_model, le_soil, le_crop, le_season = train_crop_model()
        disease_model, le_disease, le_crop_disease = train_disease_model()
        
        # Create model info
        create_model_info()
        
        print("\nModel training completed successfully!")
        print("Models saved to models/ directory")
        
    except Exception as e:
        print(f"Error during training: {str(e)}")
        return

if __name__ == "__main__":
    main()
