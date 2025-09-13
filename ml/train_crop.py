import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

# Load and preprocess data
data = pd.read_csv('../data/soil_data.csv')
features = data.drop('crop', axis=1)
target = data['crop']

# Train the model
model = RandomForestClassifier(n_estimators=100)
model.fit(features, target)

# Save the trained model
with open('../models/crop_model.pkl', 'wb') as f:
    pickle.dump(model, f)
    
print("Crop recommendation model trained and saved.")