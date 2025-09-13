import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report
import pickle
import os

class CropRecommender:
    def __init__(self):
        self.model = None
        self.label_encoder = LabelEncoder()
        self.feature_columns = None
        
    def generate_crop_data(self):
        """Generate comprehensive crop recommendation data"""
        data = []
        
        # Define soil types and their characteristics
        soil_types = {
            'alluvial': {'pH': (6.0, 7.5), 'nitrogen': (40, 60), 'phosphorus': (20, 35), 'potassium': (150, 250)},
            'black': {'pH': (6.5, 8.0), 'nitrogen': (35, 50), 'phosphorus': (15, 25), 'potassium': (200, 300)},
            'red': {'pH': (6.0, 7.0), 'nitrogen': (35, 50), 'phosphorus': (15, 30), 'potassium': (120, 200)},
            'laterite': {'pH': (5.0, 6.5), 'nitrogen': (25, 40), 'phosphorus': (10, 20), 'potassium': (100, 180)},
            'mountain': {'pH': (5.5, 7.0), 'nitrogen': (30, 45), 'phosphorus': (15, 25), 'potassium': (140, 220)},
            'desert': {'pH': (7.0, 8.5), 'nitrogen': (15, 30), 'phosphorus': (8, 15), 'potassium': (60, 120)},
            'coastal': {'pH': (6.5, 7.5), 'nitrogen': (40, 60), 'phosphorus': (20, 35), 'potassium': (160, 250)},
            'forest': {'pH': (5.0, 6.5), 'nitrogen': (45, 70), 'phosphorus': (25, 40), 'potassium': (180, 300)},
            'volcanic': {'pH': (6.0, 7.0), 'nitrogen': (45, 65), 'phosphorus': (30, 45), 'potassium': (220, 350)},
            'peat': {'pH': (4.5, 6.0), 'nitrogen': (50, 80), 'phosphorus': (35, 50), 'potassium': (250, 400)}
        }
        
        # Define crops and their requirements
        crops = {
            'rice': {'soil': ['alluvial', 'coastal'], 'temp': (20, 35), 'rainfall': (1000, 2500), 'season': 'kharif'},
            'wheat': {'soil': ['alluvial', 'black', 'loamy'], 'temp': (10, 25), 'rainfall': (400, 800), 'season': 'rabi'},
            'maize': {'soil': ['sandy_loam', 'loamy'], 'temp': (15, 30), 'rainfall': (500, 1000), 'season': 'kharif'},
            'cotton': {'soil': ['black', 'alluvial'], 'temp': (20, 40), 'rainfall': (400, 800), 'season': 'kharif'},
            'sugarcane': {'soil': ['alluvial', 'black'], 'temp': (20, 35), 'rainfall': (1000, 2000), 'season': 'all_season'},
            'jute': {'soil': ['alluvial'], 'temp': (20, 35), 'rainfall': (1000, 2500), 'season': 'kharif'},
            'groundnut': {'soil': ['sandy_loam', 'red'], 'temp': (20, 35), 'rainfall': (400, 800), 'season': 'kharif'},
            'soybean': {'soil': ['loamy', 'alluvial'], 'temp': (15, 30), 'rainfall': (600, 1000), 'season': 'kharif'},
            'mustard': {'soil': ['loamy', 'alluvial'], 'temp': (10, 25), 'rainfall': (300, 600), 'season': 'rabi'},
            'chickpea': {'soil': ['loamy', 'alluvial'], 'temp': (10, 25), 'rainfall': (300, 600), 'season': 'rabi'},
            'tomato': {'soil': ['loamy', 'alluvial'], 'temp': (15, 30), 'rainfall': (400, 800), 'season': 'all_season'},
            'onion': {'soil': ['loamy', 'alluvial'], 'temp': (15, 30), 'rainfall': (400, 800), 'season': 'rabi'},
            'potato': {'soil': ['loamy', 'alluvial'], 'temp': (10, 25), 'rainfall': (400, 800), 'season': 'rabi'},
            'banana': {'soil': ['alluvial', 'coastal'], 'temp': (20, 35), 'rainfall': (1000, 2000), 'season': 'all_season'},
            'mango': {'soil': ['loamy', 'alluvial'], 'temp': (20, 35), 'rainfall': (600, 1200), 'season': 'all_season'}
        }
        
        # Generate training data
        for soil_type, soil_props in soil_types.items():
            for crop, crop_reqs in crops.items():
                # Check if crop is suitable for this soil type
                if soil_type in crop_reqs['soil'] or 'loamy' in crop_reqs['soil']:
                    for _ in range(50):  # Generate 50 samples per suitable combination
                        # Generate soil characteristics
                        pH = np.random.uniform(soil_props['pH'][0], soil_props['pH'][1])
                        nitrogen = np.random.uniform(soil_props['nitrogen'][0], soil_props['nitrogen'][1])
                        phosphorus = np.random.uniform(soil_props['phosphorus'][0], soil_props['phosphorus'][1])
                        potassium = np.random.uniform(soil_props['potassium'][0], soil_props['potassium'][1])
                        
                        # Generate weather conditions
                        temp = np.random.uniform(crop_reqs['temp'][0], crop_reqs['temp'][1])
                        rainfall = np.random.uniform(crop_reqs['rainfall'][0], crop_reqs['rainfall'][1])
                        humidity = np.random.uniform(50, 85)
                        sunlight = np.random.uniform(6, 12)
                        
                        # Add some noise for realistic data
                        pH += np.random.normal(0, 0.2)
                        nitrogen += np.random.normal(0, 5)
                        phosphorus += np.random.normal(0, 3)
                        potassium += np.random.normal(0, 10)
                        temp += np.random.normal(0, 2)
                        rainfall += np.random.normal(0, 100)
                        
                        data.append({
                            'soil_type': soil_type,
                            'pH': round(pH, 1),
                            'nitrogen': round(nitrogen, 1),
                            'phosphorus': round(phosphorus, 1),
                            'potassium': round(potassium, 1),
                            'temperature': round(temp, 1),
                            'rainfall': round(rainfall, 1),
                            'humidity': round(humidity, 1),
                            'sunlight_hours': round(sunlight, 1),
                            'season': crop_reqs['season'],
                            'crop': crop
                        })
        
        return pd.DataFrame(data)
    
    def train_model(self):
        """Train the crop recommendation model"""
        print("Generating training data...")
        df = self.generate_crop_data()
        
        print("Preparing features...")
        # Encode categorical variables
        df['soil_type_encoded'] = self.label_encoder.fit_transform(df['soil_type'])
        df['season_encoded'] = LabelEncoder().fit_transform(df['season'])
        
        # Select features
        self.feature_columns = ['soil_type_encoded', 'pH', 'nitrogen', 'phosphorus', 'potassium',
                               'temperature', 'rainfall', 'humidity', 'sunlight_hours', 'season_encoded']
        
        X = df[self.feature_columns]
        y = df['crop']
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Train model
        print("Training crop recommendation model...")
        self.model = RandomForestClassifier(
            n_estimators=200, max_depth=15, random_state=42, class_weight='balanced'
        )
        self.model.fit(X_train, y_train)
        
        # Evaluate model
        y_pred = self.model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        print(f"Model Accuracy: {accuracy:.3f}")
        print("\nClassification Report:")
        print(classification_report(y_test, y_pred))
        
        # Save model
        os.makedirs('models', exist_ok=True)
        with open('models/crop_model.pkl', 'wb') as f:
            pickle.dump(self.model, f)
        with open('models/crop_label_encoder.pkl', 'wb') as f:
            pickle.dump(self.label_encoder, f)
        
        print("Model saved successfully!")
    
    def recommend_crop(self, soil_data, weather_data, season='kharif'):
        """Recommend best crop based on soil and weather conditions"""
        if not self.model:
            self.load_model()
        
        # Prepare input features
        soil_type_encoded = self.label_encoder.transform([soil_data['soil_type']])[0]
        season_encoded = 0 if season == 'kharif' else 1 if season == 'rabi' else 2
        
        features = np.array([[
            soil_type_encoded,
            soil_data['pH'],
            soil_data['nitrogen'],
            soil_data['phosphorus'],
            soil_data['potassium'],
            weather_data['temperature'],
            weather_data['rainfall'],
            weather_data['humidity'],
            weather_data['sunlight_hours'],
            season_encoded
        ]])
        
        # Make prediction
        crop_pred = self.model.predict(features)[0]
        probabilities = self.model.predict_proba(features)[0]
        confidence = max(probabilities) * 100
        
        # Get top 3 recommendations
        top_indices = np.argsort(probabilities)[-3:][::-1]
        top_crops = [self.model.classes_[i] for i in top_indices]
        top_confidences = [probabilities[i] * 100 for i in top_indices]
        
        return {
            'recommended_crop': crop_pred,
            'confidence': round(confidence, 1),
            'alternatives': [
                {'crop': crop, 'confidence': round(conf, 1)}
                for crop, conf in zip(top_crops[1:], top_confidences[1:])
            ]
        }
    
    def load_model(self):
        """Load pre-trained model"""
        try:
            with open('models/crop_model.pkl', 'rb') as f:
                self.model = pickle.load(f)
            with open('models/crop_label_encoder.pkl', 'rb') as f:
                self.label_encoder = pickle.load(f)
        except FileNotFoundError:
            print("Model not found. Training new model...")
            self.train_model()

if __name__ == "__main__":
    recommender = CropRecommender()
    recommender.train_model()
