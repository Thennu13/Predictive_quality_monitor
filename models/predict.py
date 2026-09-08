import joblib
import pandas as pd

# Load trained Random Forest model
model = joblib.load("ai/model.pkl")

# Example machine reading
new_data = pd.DataFrame([
    {
        "temperature": 195,
        "pressure": 4.4,
        "vibration": 0.70,
        "speed": 1120,
        "cycle_time": 10.2
    }
])

# Predict defect probability
probability = model.predict_proba(new_data)[0][1]

print("Defect Risk:", round(probability * 100, 2), "%")

# Determine risk status
if probability < 0.30:
    status = "NORMAL"
elif probability < 0.70:
    status = "WARNING"
else:
    status = "HIGH RISK"

print("Status:", status)