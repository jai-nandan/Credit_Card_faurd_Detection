import streamlit as st
import pandas as pd

from dashboard.charts import (
    merchant_chart,
    location_chart,
    device_chart,
    card_chart,
    fraud_chart,
    amount_chart,
    hour_chart,
    calculate_kpis
)


# ===========================================================
# KPI DASHBOARD
# ===========================================================

def show_kpis(df):

    kpis = calculate_kpis(df)

    c1, c2, c3 = st.columns(3)

    c4, c5, c6 = st.columns(3)

    c1.metric(
        "Total Transactions",
        f"{kpis['Total Transactions']:,}"
    )

    c2.metric(
        "Fraud Transactions",
        f"{kpis['Fraud Transactions']:,}"
    )

    c3.metric(
        "Fraud Rate",
        f"{kpis['Fraud Rate']}%"
    )

    c4.metric(
        "Total Amount",
        f"₹ {kpis['Total Amount']:,.2f}"
    )

    c5.metric(
        "Average Amount",
        f"₹ {kpis['Average Amount']:,.2f}"
    )

    c6.metric(
        "Highest Amount",
        f"₹ {kpis['Highest Amount']:,.2f}"
    )


# ===========================================================
# ANALYTICS DASHBOARD
# ===========================================================

def analytics_dashboard(df):

    st.header("📊 Transaction Analytics")

    show_kpis(df)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        if "Merchant" in df.columns:

            st.plotly_chart(
                merchant_chart(df),
                use_container_width=True
            )

    with col2:

        if "Location" in df.columns:

            st.plotly_chart(
                location_chart(df),
                use_container_width=True
            )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        if "Device" in df.columns:

            st.plotly_chart(
                device_chart(df),
                use_container_width=True
            )

    with col2:

        if "Card_Type" in df.columns:

            st.plotly_chart(
                card_chart(df),
                use_container_width=True
            )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        if "Fraud" in df.columns:

            st.plotly_chart(
                fraud_chart(df),
                use_container_width=True
            )

    with col2:

        if "Amount" in df.columns:

            st.plotly_chart(
                amount_chart(df),
                use_container_width=True
            )

    st.divider()

    if "Hour" in df.columns:

        st.plotly_chart(
            hour_chart(df),
            use_container_width=True
        )


# ===========================================================
# RECENT FRAUDS
# ===========================================================

def recent_frauds(df):

    if "Fraud" not in df.columns:

        return

    fraud_df = df[df["Fraud"] == 1]

    st.subheader("🚨 Recent Fraud Transactions")

    if fraud_df.empty:

        st.success("No Fraud Transactions Found")

    else:

        st.dataframe(
            fraud_df.tail(20),
            use_container_width=True
        )


# ===========================================================
# DATA SUMMARY
# ===========================================================

def dataset_information(df):

    st.subheader("Dataset Information")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Rows",
        len(df)
    )

    c2.metric(
        "Columns",
        len(df.columns)
    )

    memory = (
        df.memory_usage(deep=True).sum()
        / 1024
        / 1024
    )

    c3.metric(
        "Memory Usage",
        f"{memory:.2f} MB"
    )


# ===========================================================
# COMPLETE ANALYTICS PAGE
# ===========================================================

def render_analytics(df):

    dataset_information(df)

    st.divider()

    analytics_dashboard(df)

    st.divider()

    recent_frauds(df)