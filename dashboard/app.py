import streamlit as st
import pandas as pd
import joblib
from pathlib import Path
from dashboard.api_client import predict_via_api
from dashboard.model_metrics import render_model_metrics
from dashboard.evaluation import render_evaluation

# -------------------------------
# Dashboard Modules
# -------------------------------
from dashboard.analytics import render_analytics
from dashboard.gauges import (
    fraud_probability_gauge,
    risk_score_gauge,
    get_risk_level
)
from dashboard.pdf_report import generate_pdf_report
from dashboard.shap_utils import (
    calculate_shap_values,
    feature_importance_plot,
    waterfall_plot,
    explanation_dataframe
)

from src.predict import predict_transaction

# -------------------------------
# Page Configuration
# -------------------------------

st.set_page_config(
    page_title="AI Credit Card Fraud Detection",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------
# Base Directory
# -------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

# -------------------------------
# Load CSS
# -------------------------------

css_path = Path(__file__).parent / "style.css"

if css_path.exists():
    with open(css_path) as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

# -------------------------------
# Load Model
# -------------------------------

MODEL_PATH = BASE_DIR / "models" / "fraud_model.pkl"

model = joblib.load(MODEL_PATH)

# -------------------------------
# Load Dataset
# -------------------------------

DATA_PATH = (
    BASE_DIR
    / "data"
    / "synthetic"
    / "real_world_transactions.csv"
)

if DATA_PATH.exists():
    df = pd.read_csv(DATA_PATH)
else:
    df = pd.DataFrame()

# -------------------------------
# Header
# -------------------------------

st.title("💳 AI Credit Card Fraud Detection")

st.caption(
    "Professional Banking Fraud Detection Dashboard powered by Machine Learning"
)

st.divider()

# =====================================================
# Sidebar
# =====================================================

st.sidebar.image(
    "https://img.icons8.com/color/96/bank-card-back-side.png",
    width=80
)

st.sidebar.title("Transaction Details")

amount = st.sidebar.number_input(
    "Transaction Amount (₹)",
    min_value=0.0,
    value=500.0,
    step=100.0
)

hour = st.sidebar.slider(
    "Transaction Hour",
    0,
    23,
    10
)

merchant = st.sidebar.selectbox(
    "Merchant",
    [
        "Amazon",
        "Flipkart",
        "Myntra",
        "Swiggy",
        "Zomato",
        "Reliance",
        "DMart",
        "Petrol Pump",
        "Medical Store",
        "Airport"
    ]
)

location = st.sidebar.selectbox(
    "Location",
    [
        "Delhi",
        "Mumbai",
        "Punjab",
        "Bangalore",
        "Chennai",
        "Hyderabad",
        "Kolkata"
    ]
)

device = st.sidebar.selectbox(
    "Device",
    [
        "Android",
        "iPhone",
        "Laptop"
    ]
)

card_type = st.sidebar.selectbox(
    "Card Type",
    [
        "Visa",
        "MasterCard",
        "RuPay"
    ]
)

international = st.sidebar.checkbox(
    "International Transaction"
)

weekend = st.sidebar.checkbox(
    "Weekend Transaction"
)

previous_fraud = st.sidebar.checkbox(
    "Previous Fraud History"
)

predict_btn = st.sidebar.button(
    "🔍 Predict Fraud"
)

# =====================================================
# Input DataFrame
# =====================================================

input_df = pd.DataFrame({

    "Amount": [amount],

    "Hour": [hour],

    "Merchant": [merchant],

    "Location": [location],

    "Device": [device],

    "Card_Type": [card_type],

    "International": [int(international)],

    "Weekend": [int(weekend)],

    "Previous_Fraud": [int(previous_fraud)]

})

# =====================================================
# Helper Function
# =====================================================

def generate_reasons():

    reasons = []

    if amount >= 30000:
        reasons.append("Large transaction amount")

    if international:
        reasons.append("International transaction")

    if previous_fraud:
        reasons.append("Customer has previous fraud history")

    if weekend:
        reasons.append("Weekend transaction")

    if hour <= 5 or hour >= 23:
        reasons.append("Transaction at unusual time")

    if len(reasons) == 0:
        reasons.append("No suspicious behaviour detected")

    return reasons

# =====================================================
# Prediction Starts Here
# =====================================================


if predict_btn:

    transaction_data = {

        "Amount": amount,

        "Hour": hour,

        "Merchant": merchant,

        "Location": location,

        "Device": device,

        "Card_Type": card_type,

        "International": int(international),

        "Weekend": int(weekend),

        "Previous_Fraud": int(previous_fraud)

    }


    result = predict_via_api(
        transaction_data
    )


    if "prediction" not in result:

        st.error(
            "FastAPI did not return prediction"
        )

        st.json(result)

        st.stop()



    prediction = result["prediction"]

    probability = float(
        result["probability"]
    )

    risk = float(
        result["risk_score"]
    )

    status = result["status"]

    reasons = result["reasons"]


    st.divider()

    st.header(
        "Prediction Result"
    )


    c1, c2, c3 = st.columns(3)


    c1.metric(
        "Prediction",
        "🚨 Fraud"
        if prediction == "Fraud"
        else "✅ Genuine"
    )


    c2.metric(
        "Fraud Probability",
        f"{probability:.2f}%"
    )


    c3.metric(
        "Risk Score",
        f"{risk}/100"
    )


    st.divider()

    st.header(
        "📈 Risk Dashboard"
    )


    g1,g2 = st.columns(2)


    with g1:

        st.plotly_chart(
            fraud_probability_gauge(
                probability / 100
            ),
            use_container_width=True
        )


    with g2:

        st.plotly_chart(
            risk_score_gauge(
                risk
            ),
            use_container_width=True
        )


    level = get_risk_level(
        risk
    )


    if "SAFE" in level:

        st.success(level)

    elif "LOW" in level:

        st.info(level)

    elif "MEDIUM" in level:

        st.warning(level)

    else:

        st.error(level)



    st.divider()


    st.subheader(
        "🚨 Fraud Reasons"
    )


    for reason in reasons:

        st.write(
            "✔",
            reason
        )
    # ==========================================
    # Gauge Charts
    # ==========================================

    st.divider()

    st.header("📈 Risk Dashboard")

    g1, g2 = st.columns(2)

    with g1:

      st.plotly_chart(
        fraud_probability_gauge(probability / 100),
        use_container_width=True,
        key="fraud_probability_gauge"
    )


    with g2:

      st.plotly_chart(
        risk_score_gauge(risk),
        use_container_width=True,
        key="risk_score_gauge"
    )

    level = get_risk_level(risk)

    if "SAFE" in level:
        st.success(level)

    elif "LOW" in level:
        st.info(level)

    elif "MEDIUM" in level:
        st.warning(level)

    elif "HIGH" in level:
        st.warning(level)

    else:
        st.error(level)

    # ==========================================
    # Fraud Reasons
    # ==========================================


    st.divider()

    st.subheader("🚨 Possible Fraud Reasons")

    for reason in reasons:
        st.write("✔", reason)

    # ==========================================
    # Transaction Summary
    # ==========================================

    st.divider()

    st.subheader("📋 Transaction Summary")

    summary = pd.DataFrame({

        "Field":[

            "Amount",

            "Hour",

            "Merchant",

            "Location",

            "Device",

            "Card Type",

            "International",

            "Weekend",

            "Previous Fraud"

        ],

        "Value":[

            amount,

            hour,

            merchant,

            location,

            device,

            card_type,

            "Yes" if international else "No",

            "Yes" if weekend else "No",

            "Yes" if previous_fraud else "No"

        ]

    })

    st.dataframe(
        summary,
        use_container_width=True
    )

    # ==========================================
    # SHAP Explainability
    # ==========================================

    st.divider()

    st.header("🤖 AI Explainability")

    try:

        shap_values = calculate_shap_values(
             model,
         input_df
        )
        feature_importance_plot(
          shap_values
       )

        waterfall_plot(
         shap_values
     )

        explanation = explanation_dataframe(
        shap_values,
         input_df
    )

        st.dataframe(
            explanation,
            use_container_width=True
        )

    except Exception as e:

        st.info(
            "SHAP explanation unavailable."
        )

        st.code(str(e))

    # ==========================================
    # PDF Report
    # ==========================================

    st.divider()

    reports = BASE_DIR / "reports"

    reports.mkdir(
        exist_ok=True
    )

    pdf_path = reports / "fraud_report.pdf"

    try:

        generate_pdf_report(

            transaction=input_df,

            prediction=prediction,

            probability=probability,

            risk=risk,

            reasons=reasons,

            output_path=pdf_path

        )

        with open(pdf_path, "rb") as pdf:

            st.download_button(

                label="📄 Download Fraud Report",

                data=pdf,

                file_name="fraud_report.pdf",

                mime="application/pdf"

            )

    except Exception as e:

        st.warning(
            "Unable to generate PDF report."
        )

        st.code(str(e))

# ============================================================
# BATCH FRAUD DETECTION
# ============================================================

st.divider()

st.header("📂 Batch Fraud Detection")

uploaded_file = st.file_uploader(
    "Upload Transaction CSV",
    type=["csv"]
)

if uploaded_file is not None:

    batch_df = pd.read_csv(uploaded_file)

    st.subheader("Uploaded Transactions")

    st.dataframe(
        batch_df,
        use_container_width=True
    )

    if st.button("🚀 Predict All Transactions"):

        try:

            predictions = model.predict(batch_df)

            probabilities = model.predict_proba(batch_df)[:, 1]

        except Exception:

            prediction_results = []

            probability_results = []

            for i in range(len(batch_df)):

                row = batch_df.iloc[[i]]

                result = predict_transaction(row)

                prediction_results.append(1 if result["prediction"] == "Fraud" else 0)

                probability_results.append(result["probability"] / 100)

            predictions = prediction_results

            probabilities = probability_results

        batch_df["Prediction"] = [

            "Fraud"

            if p == 1

            else "Genuine"

            for p in predictions

        ]

        batch_df["Fraud Probability"] = (

            pd.Series(probabilities)

            .round(4)

        )

        batch_df["Risk Score"] = (

            pd.Series(probabilities)

            * 100

        ).round(0)

        fraud_transactions = (

            batch_df["Prediction"]

            == "Fraud"

        ).sum()

        genuine_transactions = (

            batch_df["Prediction"]

            == "Genuine"

        ).sum()

        total_transactions = len(batch_df)

        fraud_rate = (

            fraud_transactions

            / total_transactions

            * 100

        )

        st.success(

            "Prediction Completed Successfully"

        )

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(

            "Total",

            total_transactions

        )

        c2.metric(

            "Fraud",

            fraud_transactions

        )

        c3.metric(

            "Genuine",

            genuine_transactions

        )

        c4.metric(

            "Fraud Rate",

            f"{fraud_rate:.2f}%"

        )

        st.subheader(

            "Prediction Results"

        )

        st.dataframe(

            batch_df,

            use_container_width=True

        )

        fraud_only = batch_df[

            batch_df["Prediction"] == "Fraud"

        ]

        if len(fraud_only) > 0:

            st.subheader(

                "🚨 Fraud Transactions"

            )

            st.dataframe(

                fraud_only,

                use_container_width=True

            )

        csv = batch_df.to_csv(

            index=False

        ).encode("utf-8")

        st.download_button(

            label="⬇ Download Prediction Report",

            data=csv,

            file_name="prediction_results.csv",

            mime="text/csv"

        )

# ============================================================
# ANALYTICS DASHBOARD
# ============================================================

st.divider()

st.header("📊 Live Fraud Analytics Dashboard")

if not df.empty:

    try:

        render_analytics(df)

    except Exception as e:

        st.warning("Analytics module error.")

        st.code(str(e))

    st.divider()

    st.header("📈 Quick Statistics")

    col1, col2, col3, col4 = st.columns(4)

    total_transactions = len(df)

    total_fraud = (
        int(df["Fraud"].sum())
        if "Fraud" in df.columns
        else 0
    )

    fraud_rate = (
        total_fraud / total_transactions * 100
        if total_transactions > 0
        else 0
    )

    total_amount = (
        df["Amount"].sum()
        if "Amount" in df.columns
        else 0
    )

    col1.metric(
        "Transactions",
        f"{total_transactions:,}"
    )

    col2.metric(
        "Fraud Cases",
        f"{total_fraud:,}"
    )

    col3.metric(
        "Fraud Rate",
        f"{fraud_rate:.2f}%"
    )

    col4.metric(
        "Total Amount",
        f"₹ {total_amount:,.2f}"
    )

    st.divider()

    c1, c2 = st.columns(2)

    with c1:

        if "Merchant" in df.columns:

            st.subheader("🏪 Top Merchants")

            merchant_df = (
                df["Merchant"]
                .value_counts()
                .reset_index()
            )

            merchant_df.columns = [
                "Merchant",
                "Transactions"
            ]

            st.dataframe(
                merchant_df,
                use_container_width=True
            )

    with c2:

        if "Location" in df.columns:

            st.subheader("🌍 Top Locations")

            location_df = (
                df["Location"]
                .value_counts()
                .reset_index()
            )

            location_df.columns = [
                "Location",
                "Transactions"
            ]

            st.dataframe(
                location_df,
                use_container_width=True
            )

    st.divider()

    st.subheader("💳 Dataset Preview")

    st.dataframe(
        df.head(20),
        use_container_width=True
    )

    with st.expander("Dataset Information"):

        st.write(
            f"Rows : {df.shape[0]}"
        )

        st.write(
            f"Columns : {df.shape[1]}"
        )

        st.write("Columns")

        st.write(
            list(df.columns)
        )

else:

    st.info(
        "Dataset not found. Analytics unavailable."
    )
st.divider()

st.header(
    "📊 Model Evaluation"
)

render_model_metrics()

st.divider()

st.header(
    "📊 ML Model Evaluation"
)

render_evaluation()
# ============================================================
# FOOTER
# ============================================================

st.divider()

st.markdown(
    """
    <center>

    <h4>💳 AI Credit Card Fraud Detection System</h4>

    <p>
    Developed using <b>Python</b>,
    <b>Scikit-Learn</b>,
    <b>Streamlit</b>,
    <b>Plotly</b>,
    <b>SHAP</b>,
    and
    <b>ReportLab</b>.
    </p>

    <p>
    Professional Banking Dashboard for
    Real-Time Fraud Detection.
    </p>

    </center>
    """,
    unsafe_allow_html=True
)