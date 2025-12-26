import joblib
import json

model = joblib.load("model.joblib")

model_data = {
    "coefficients": model.coef_.tolist(),
    "intercept": model.intercept_
}

with open("model.json", "w") as f:
    json.dump(model_data, f)

print("✅ Model exported to model.json")
