import pandas as pd
import joblib
from sklearn.ensemble import IsolationForest

# Load manufacturing dataset
data = pd.read_csv("../data/manufacturing_data.csv")

# Parameters used for drift detection
features = [
    "temperature",
    "pressure",
    "vibration",
    "speed",
    "cycle_time"
]

X = data[features]

# Isolation Forest detects unusual changes
drift_model = IsolationForest(
    n_estimators=100,
    contamination=0.1,
    random_state=42
)

# Train drift detection model
drift_model.fit(X)

# Save the trained model
joblib.dump(drift_model, "drift_model.pkl")

print("Drift detection model trained successfully!")
print("Model saved as drift_model.pkl")