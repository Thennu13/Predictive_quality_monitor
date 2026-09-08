import joblib
import pandas as pd

# Load AI models
defect_model = None
drift_model = None


def load_models():
    global defect_model, drift_model

    defect_model = joblib.load("ai/model.pkl")
    drift_model = joblib.load("ai/drift_model.pkl")


def analyze_machine(
    temperature,
    pressure,
    vibration,
    speed,
    cycle_time
):

    data = pd.DataFrame([
        {
            "temperature": temperature,
            "pressure": pressure,
            "vibration": vibration,
            "speed": speed,
            "cycle_time": cycle_time
        }
    ])

    # -----------------------------
    # Defect prediction
    # -----------------------------

    defect_probability = defect_model.predict_proba(data)[0][1]

    risk_percentage = round(defect_probability * 100, 2)

    # -----------------------------
    # Drift detection
    # -----------------------------

    drift_result = drift_model.predict(data)[0]

    if drift_result == -1:
        drift_detected = True
    else:
        drift_detected = False

    # -----------------------------
    # Overall status
    # -----------------------------

    if risk_percentage < 30 and not drift_detected:
        status = "NORMAL"

    elif risk_percentage < 70 or drift_detected:
        status = "WARNING"

    else:
        status = "HIGH RISK"

    # -----------------------------
    # Recommendation
    # -----------------------------

    if status == "NORMAL":

        recommendation = (
            "Machine operating normally. "
            "Continue monitoring."
        )

    elif status == "WARNING":

        recommendation = (
            "Process drift detected. "
            "Inspect temperature, pressure and vibration."
        )

    else:

        recommendation = (
            "High defect risk detected. "
            "Inspect and adjust the machine immediately."
        )

    return {
        "drift_detected": drift_detected,
        "defect_probability": risk_percentage,
        "status": status,
        "recommendation": recommendation
    }