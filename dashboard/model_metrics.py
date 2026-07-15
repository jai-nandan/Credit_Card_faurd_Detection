import streamlit as st
import json
from pathlib import Path
import pandas as pd
import plotly.express as px


def render_model_metrics():

    BASE_DIR = Path(__file__).resolve().parent.parent

    metrics_path = (
        BASE_DIR /
        "models" /
        "model_metrics.json"
    )


    if not metrics_path.exists():

        st.warning(
            "Model metrics file not found"
        )

        return


    with open(metrics_path) as f:

        metrics = json.load(f)



    # Handle list JSON

    if isinstance(metrics, list):

        if len(metrics) == 0:

            st.warning(
                "Metrics file is empty"
            )

            return


        metrics = metrics[0]



    if not isinstance(metrics, dict):

        st.error(
            "Invalid metrics format"
        )

        return



    st.subheader(
        "🤖 Model Performance"
    )


    col1,col2,col3,col4 = st.columns(4)



    accuracy = metrics.get(
        "accuracy",
        metrics.get("Accuracy",0)
    )


    precision = metrics.get(
        "precision",
        metrics.get("Precision",0)
    )


    recall = metrics.get(
        "recall",
        metrics.get("Recall",0)
    )


    f1 = metrics.get(
        "f1_score",
        metrics.get("F1 Score",0)
    )



    col1.metric(
        "Accuracy",
        f"{accuracy*100:.2f}%"
    )


    col2.metric(
        "Precision",
        f"{precision*100:.2f}%"
    )


    col3.metric(
        "Recall",
        f"{recall*100:.2f}%"
    )


    col4.metric(
        "F1 Score",
        f"{f1*100:.2f}%"
    )



    metric_df = pd.DataFrame({

        "Metric":[

            "Accuracy",
            "Precision",
            "Recall",
            "F1 Score"

        ],

        "Score":[

            accuracy,
            precision,
            recall,
            f1

        ]

    })



    fig = px.bar(

        metric_df,

        x="Metric",

        y="Score",

        title="Model Evaluation Metrics"

    )


    st.plotly_chart(

        fig,

        use_container_width=True,

        key="evaluation_metrics_chart"

    )