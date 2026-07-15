import joblib
from pathlib import Path

from src.fraud_rules import get_fraud_reasons
from src.risk_score import calculate_risk
# -----------------------------
# Load Model
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "fraud_model.pkl"

model = joblib.load(MODEL_PATH)


# -----------------------------
# Prediction Function
# -----------------------------
def predict_transaction(data):

    prediction = model.predict(data)[0]

    probability = model.predict_proba(data)[0][1]

    risk, status = calculate_risk(probability)

    reasons = get_fraud_reasons(data.iloc[0])

    return {

        "prediction": "Fraud" if prediction == 1 else "Genuine",

        "probability": round(probability * 100, 2),

        "risk_score": risk,

        "status": status,

        "reasons": reasons

    }