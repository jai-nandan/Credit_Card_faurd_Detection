import streamlit as st
import pandas as pd
import numpy as np
import shap
import matplotlib.pyplot as plt


def calculate_shap_values(model, data):

    try:

        # Get preprocessing part

        if hasattr(model, "named_steps"):

            preprocessor = model.named_steps["preprocessor"]

            classifier = model.named_steps["model"]

        else:

            raise Exception(
                "Model is not a pipeline"
            )


        # Transform input

        transformed_data = (
            preprocessor
            .transform(data)
        )


        # Feature names

        feature_names = (
            preprocessor
            .get_feature_names_out()
        )


        transformed_df = pd.DataFrame(

            transformed_data,

            columns=feature_names

        )


        # Tree model explanation

        explainer = shap.TreeExplainer(
            classifier
        )


        shap_values = explainer.shap_values(
            transformed_df
        )


        return {

            "values": shap_values,

            "data": transformed_df,

            "features": feature_names

        }


    except Exception as e:

        raise Exception(
            f"SHAP calculation failed: {e}"
        )



def feature_importance_plot(shap_result):

    values = shap_result["values"]

    features = shap_result["features"]


    if isinstance(values, list):

        values = values[1]


    importance = np.abs(
        values
    ).mean(axis=0)


    importance_df = pd.DataFrame({

        "Feature": features,

        "Importance": importance

    })


    importance_df = (
        importance_df
        .sort_values(
            "Importance",
            ascending=False
        )
        .head(15)
    )


    st.subheader(
        "Feature Importance"
    )


    st.bar_chart(
        importance_df.set_index(
            "Feature"
        )
    )



def waterfall_plot(shap_result):

    st.subheader(
        "SHAP Explanation"
    )


    values = shap_result["values"]

    data = shap_result["data"]


    if isinstance(values,list):

        values = values[1]


    explanation = shap.Explanation(

        values=values[0],

        base_values=0,

        data=data.iloc[0],

        feature_names=data.columns

    )


    fig = plt.figure()


    shap.plots.waterfall(

        explanation,

        show=False

    )


    st.pyplot(
        fig
    )



def explanation_dataframe(
        shap_result,
        input_df
):


    values = shap_result["values"]

    features = shap_result["features"]


    if isinstance(values,list):

        values = values[1]


    result = pd.DataFrame({

        "Feature":
            features,

        "SHAP Value":
            values[0]

    })


    result["Impact"] = np.where(

        result["SHAP Value"] > 0,

        "Increases Fraud Risk",

        "Reduces Fraud Risk"

    )


    return (

        result

        .sort_values(

            "SHAP Value",

            ascending=False

        )

    )