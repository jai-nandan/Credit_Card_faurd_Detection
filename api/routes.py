from fastapi import APIRouter, HTTPException
import pandas as pd
import joblib

from api.schemas import (
    Transaction,
    PredictionResponse
)

from api.config import MODEL_PATH


router = APIRouter()


# -----------------------------
# Load Model
# -----------------------------

try:

    model = joblib.load(
        MODEL_PATH
    )

except Exception as e:

    raise Exception(
        f"Model loading failed: {e}"
    )



# -----------------------------
# Fraud Reason Generator
# -----------------------------

def generate_reasons(data):

    reasons = []


    if data["Amount"] >= 30000:
        reasons.append(
            "Large transaction amount"
        )


    if data["International"] == 1:
        reasons.append(
            "International transaction"
        )


    if data["Previous_Fraud"] == 1:
        reasons.append(
            "Previous fraud history detected"
        )


    if data["Hour"] <= 5 or data["Hour"] >= 23:
        reasons.append(
            "Transaction at unusual time"
        )


    if data["Weekend"] == 1:
        reasons.append(
            "Weekend transaction"
        )


    if len(reasons) == 0:

        reasons.append(
            "No suspicious activity detected"
        )


    return reasons



# -----------------------------
# Home API
# -----------------------------

@router.get("/")
def home():

    return {

        "message":
        "AI Fraud Detection API Running"

    }




# -----------------------------
# Prediction API
# -----------------------------

@router.post(
    "/predict",
    response_model=PredictionResponse
)
def predict(
    transaction: Transaction
):

    try:

        # Convert input to dataframe

        input_data = pd.DataFrame(
            [
                transaction.model_dump()
            ]
        )


        # Prediction

        prediction_output = model.predict(
            input_data
        )[0]


        # Probability

        if hasattr(model, "predict_proba"):

            probability = (
                model.predict_proba(input_data)[0][1]
                * 100
            )

        else:

            probability = (
                100
                if prediction_output
                else 0
            )



        probability = round(
            float(probability),
            2
        )



        # Handle different model outputs

        if prediction_output in [
            1,
            "1",
            "Fraud",
            "fraud"
        ]:

            prediction = "Fraud"

        else:

            prediction = "Genuine"



        # Risk score

        risk_score = probability



        # Risk status

        if risk_score < 30:

            status = "SAFE"


        elif risk_score < 60:

            status = "MEDIUM"


        elif risk_score < 80:

            status = "HIGH"


        else:

            status = "CRITICAL"



        reasons = generate_reasons(
            transaction.model_dump()
        )



        return {

            "prediction":
                prediction,


            "probability":
                probability,


            "risk_score":
                risk_score,


            "status":
                status,


            "reasons":
                reasons

        }



    except Exception as e:


        raise HTTPException(

            status_code=500,

            detail=str(e)

        )