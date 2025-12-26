import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

# Load dataset
data = pd.read_csv("crop_data.csv")

print("Columns found:", data.columns.tolist())

# Select features and target
X = data[['rainfall', 'temperature', 'humidity', 'ph']]
y = data['yield']

# Train model
model = LinearRegression()
model.fit(X, y)

# Save model
joblib.dump(model, "model.joblib")

print("✅ Model trained and saved as model.joblib")
