import pandas as pd

from predict import model


def batch_prediction(file):


    df = pd.read_csv(file)


    predictions = model.predict(df)


    probabilities = (
        model.predict_proba(df)[:,1]
        *
        100
    )


    df["Prediction"] = predictions

    df["Fraud_Probability"] = probabilities


    df.to_csv(
        "reports/predictions.csv",
        index=False
    )


    return df