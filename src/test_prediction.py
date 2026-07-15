import pandas as pd

from predict import predict_transaction

# -----------------------------
# Sample Transaction
# -----------------------------
sample = pd.DataFrame({

    "Amount": [45000],

    "Hour": [2],

    "Merchant": ["Airport"],

    "Location": ["Delhi"],

    "Device": ["Android"],

    "Card_Type": ["Visa"],

    "International": [1],

    "Weekend": [0],

    "Previous_Fraud": [1]

})

# -----------------------------
# Predict
# -----------------------------
result = predict_transaction(sample)

print("\nPrediction Result\n")

print("Prediction :", result["prediction"])

print("Probability:", result["probability"], "%")

print("Risk Score :", result["risk_score"])

print("Status     :", result["status"])

print("\nReasons:")

for reason in result["reasons"]:

    print("✔", reason)