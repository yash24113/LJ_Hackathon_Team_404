import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

# Load and preprocess data
data = pd.read_csv('../data/weather_data.csv')
features = data[['year', 'month', 'day']]
target = data['avg_temp']

# Train the model
model = LinearRegression()
model.fit(features, target)

# Save the trained model
with open('../models/temp_model.pkl', 'wb') as f:
    pickle.dump(model, f)
    
print("Temperature prediction model trained and saved.")