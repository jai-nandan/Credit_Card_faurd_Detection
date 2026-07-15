from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse

import pandas as pd
import joblib

from pathlib import Path
import tempfile
import os

from pydantic import BaseModel

from src.risk_score import calculate_risk
from src.fraud_rules import get_fraud_reasons


# =====================================================
# FastAPI App
# =====================================================

app = FastAPI(

    title="AI Credit Card Fraud Detection API",

    description="Production API for AI Credit Card Fraud Detection",

    version="1.0.0"

)



# =====================================================
# Load Model
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = (
    BASE_DIR /
    "models" /
    "fraud_model.pkl"
)


try:

    model = joblib.load(
        MODEL_PATH
    )

    MODEL_STATUS = "Loaded"


except Exception as e:

    model = None

    MODEL_STATUS = f"Error: {e}"



# =====================================================
# Request Schema
# =====================================================

class Transaction(BaseModel):

    Amount: float

    Hour: int

    Merchant: str

    Location: str

    Device: str

    Card_Type: str

    International: int

    Weekend: int

    Previous_Fraud: int



# =====================================================
# Home
# =====================================================

@app.get("/")
def home():

    return {

        "message":
            "AI Credit Card Fraud Detection API",

        "version":
            "1.0.0",

        "status":
            MODEL_STATUS

    }



# =====================================================
# Health Check
# =====================================================

@app.get("/health")
def health():

    return {

        "status":
            "Healthy",

        "model":
            MODEL_STATUS

    }



# =====================================================
# Single Transaction Prediction
# =====================================================

@app.post("/predict")
def predict(
    transaction: Transaction
):

    try:


        if model is None:

            raise HTTPException(

                status_code=500,

                detail="Model not loaded"

            )



        # Convert input

        df = pd.DataFrame(

            [
                transaction.model_dump()
            ]

        )



        # ML Prediction

        prediction_value = model.predict(
            df
        )[0]



        probability = (

            model.predict_proba(df)[0][1]

        )



        # Convert probability

        probability_percent = round(

            probability * 100,

            2

        )



        # Risk score

        risk_score, status = calculate_risk(

            probability_percent

        )



        # Fraud explanation

        if probability_percent >= 50:


            reasons = get_fraud_reasons(

                df.iloc[0]

            )


        else:


            reasons = [

                "No suspicious behaviour detected"

            ]



        # Final response

        return {


            "prediction":

                "Fraud"

                if prediction_value in [

                    1,

                    "1",

                    "Fraud",

                    "fraud"

                ]

                else "Genuine",



            "probability":

                probability_percent,



            "risk_score":

                risk_score,



            "status":

                status,



            "reasons":

                reasons


        }



    except Exception as e:


        return JSONResponse(

            status_code=500,

            content={

                "error":
                    str(e)

            }

        )




# =====================================================
# Batch Prediction
# =====================================================

@app.post("/batch_predict")
async def batch_predict(

    file: UploadFile = File(...)

):


    try:


        if model is None:

            raise HTTPException(

                status_code=500,

                detail="Model not loaded"

            )



        suffix = Path(
            file.filename
        ).suffix



        with tempfile.NamedTemporaryFile(

            delete=False,

            suffix=suffix

        ) as tmp:


            tmp.write(

                await file.read()

            )

            temp_path = tmp.name



        df = pd.read_csv(

            temp_path

        )



        predictions = model.predict(

            df

        )



        probabilities = (

            model.predict_proba(df)[:,1]

        )



        df["Prediction"] = [

            "Fraud"

            if p in [1,"Fraud"]

            else "Genuine"

            for p in predictions

        ]



        df["Fraud_Probability"] = (

            probabilities * 100

        ).round(2)



        output_file = (

            BASE_DIR /

            "reports" /

            "batch_predictions.csv"

        )


        output_file.parent.mkdir(

            exist_ok=True

        )


        df.to_csv(

            output_file,

            index=False

        )



        os.remove(

            temp_path

        )



        return {


            "message":

                "Batch Prediction Completed",



            "total_transactions":

                len(df),



            "fraud_transactions":

                int(

                    (

                    df["Prediction"]

                    == "Fraud"

                    ).sum()

                ),



            "genuine_transactions":

                int(

                    (

                    df["Prediction"]

                    == "Genuine"

                    ).sum()

                ),



            "output_file":

                str(output_file)


        }



    except Exception as e:


        return JSONResponse(

            status_code=500,

            content={

                "error":
                    str(e)

            }

        )



# =====================================================
# Model Information
# =====================================================

@app.get("/model_info")
def model_info():


    model_name = "Unavailable"


    if model:


        try:

            model_name = type(

                model.named_steps["model"]

            ).__name__


        except:


            model_name = type(model).__name__



    return {


        "model_name":

            model_name,



        "status":

            MODEL_STATUS,



        "api_version":

            "1.0.0"


    }