import streamlit as st
import joblib
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path

from sklearn.metrics import (
    confusion_matrix,
    roc_curve,
    auc
)


def render_evaluation():

    BASE_DIR = Path(__file__).resolve().parent.parent


    MODEL_PATH = (
        BASE_DIR /
        "models" /
        "fraud_model.pkl"
    )


    DATA_PATH = (
        BASE_DIR /
        "data" /
        "synthetic" /
        "real_world_transactions.csv"
    )


    if not MODEL_PATH.exists():

        st.warning(
            "Model not found"
        )

        return


    if not DATA_PATH.exists():

        st.warning(
            "Dataset not found"
        )

        return


    model = joblib.load(
        MODEL_PATH
    )


    df = pd.read_csv(
        DATA_PATH
    )


    X = df.drop(
        "Fraud",
        axis=1
    )


    y = df["Fraud"]



    predictions = model.predict(X)


    probabilities = model.predict_proba(X)[:,1]



    # =============================
    # Confusion Matrix
    # =============================

    st.subheader(
        "📌 Confusion Matrix"
    )


    cm = confusion_matrix(
        y,
        predictions
    )


    fig, ax = plt.subplots()


    ax.imshow(cm)


    ax.set_xlabel(
        "Predicted"
    )


    ax.set_ylabel(
        "Actual"
    )


    for i in range(2):

        for j in range(2):

            ax.text(
                j,
                i,
                cm[i,j],
                ha="center",
                va="center"
            )


    st.pyplot(
        fig
    )



    # =============================
    # ROC Curve
    # =============================

    st.subheader(
        "📈 ROC Curve"
    )


    fpr, tpr, _ = roc_curve(

        y,

        probabilities

    )


    roc_auc = auc(

        fpr,

        tpr

    )


    fig2, ax2 = plt.subplots()


    ax2.plot(

        fpr,

        tpr,

        label=f"AUC = {roc_auc:.3f}"

    )


    ax2.set_xlabel(
        "False Positive Rate"
    )


    ax2.set_ylabel(
        "True Positive Rate"
    )


    ax2.legend()


    st.pyplot(
        fig2
    )