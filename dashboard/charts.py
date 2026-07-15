import plotly.express as px
import plotly.graph_objects as go
import pandas as pd


# ==========================================
# Merchant Distribution
# ==========================================

def merchant_chart(df):

    merchant = (
        df["Merchant"]
        .value_counts()
        .reset_index()
    )

    merchant.columns = ["Merchant", "Transactions"]

    fig = px.bar(
        merchant,
        x="Merchant",
        y="Transactions",
        text="Transactions",
        template="plotly_dark",
        color="Transactions",
        color_continuous_scale="Blues"
    )

    fig.update_layout(
        title="Transactions by Merchant",
        height=420,
        xaxis_title="Merchant",
        yaxis_title="Transactions"
    )

    return fig


# ==========================================
# Location Distribution
# ==========================================

def location_chart(df):

    location = (
        df["Location"]
        .value_counts()
        .reset_index()
    )

    location.columns = ["Location", "Transactions"]

    fig = px.bar(
        location,
        x="Location",
        y="Transactions",
        text="Transactions",
        template="plotly_dark",
        color="Transactions",
        color_continuous_scale="Teal"
    )

    fig.update_layout(
        title="Transactions by Location",
        height=420
    )

    return fig


# ==========================================
# Device Distribution
# ==========================================

def device_chart(df):

    device = (
        df["Device"]
        .value_counts()
        .reset_index()
    )

    device.columns = ["Device", "Count"]

    fig = px.pie(
        device,
        names="Device",
        values="Count",
        hole=.55,
        template="plotly_dark"
    )

    fig.update_layout(
        title="Device Distribution",
        height=420
    )

    return fig


# ==========================================
# Card Type
# ==========================================

def card_chart(df):

    card = (
        df["Card_Type"]
        .value_counts()
        .reset_index()
    )

    card.columns = ["Card Type", "Count"]

    fig = px.pie(
        card,
        names="Card Type",
        values="Count",
        hole=.55,
        template="plotly_dark"
    )

    fig.update_layout(
        title="Card Type Distribution",
        height=420
    )

    return fig


# ==========================================
# Fraud Distribution
# ==========================================

def fraud_chart(df):

    fraud = (
        df["Fraud"]
        .value_counts()
        .reset_index()
    )

    fraud.columns = ["Type", "Count"]

    fraud["Type"] = fraud["Type"].map(
        {
            0: "Genuine",
            1: "Fraud"
        }
    )

    fig = px.pie(
        fraud,
        names="Type",
        values="Count",
        hole=.60,
        template="plotly_dark"
    )

    fig.update_layout(
        title="Fraud vs Genuine",
        height=450
    )

    return fig


# ==========================================
# Amount Histogram
# ==========================================

def amount_chart(df):

    fig = px.histogram(
        df,
        x="Amount",
        nbins=40,
        template="plotly_dark"
    )

    fig.update_layout(
        title="Transaction Amount Distribution",
        height=420
    )

    return fig


# ==========================================
# Hourly Transactions
# ==========================================

def hour_chart(df):

    hour = (
        df.groupby("Hour")
        .size()
        .reset_index(name="Transactions")
    )

    fig = px.line(
        hour,
        x="Hour",
        y="Transactions",
        markers=True,
        template="plotly_dark"
    )

    fig.update_layout(
        title="Hourly Transactions",
        height=420
    )

    return fig


# ==========================================
# Risk Score Histogram
# ==========================================

def risk_chart(df):

    if "Risk Score" not in df.columns:
        return None

    fig = px.histogram(
        df,
        x="Risk Score",
        nbins=20,
        template="plotly_dark"
    )

    fig.update_layout(
        title="Risk Score Distribution",
        height=420
    )

    return fig


# ==========================================
# Fraud Timeline
# ==========================================

def fraud_timeline(df):

    if "Timestamp" not in df.columns:

        return None

    timeline = (
        df.groupby("Timestamp")
        .size()
        .reset_index(name="Transactions")
    )

    fig = px.line(
        timeline,
        x="Timestamp",
        y="Transactions",
        template="plotly_dark"
    )

    fig.update_layout(
        title="Transaction Timeline",
        height=420
    )

    return fig


# ==========================================
# KPI Cards
# ==========================================

def calculate_kpis(df):

    total_transactions = len(df)

    total_fraud = (
        df["Fraud"].sum()
        if "Fraud" in df.columns
        else 0
    )

    fraud_rate = (
        total_fraud / total_transactions * 100
        if total_transactions
        else 0
    )

    total_amount = (
        df["Amount"].sum()
        if "Amount" in df.columns
        else 0
    )

    average_amount = (
        df["Amount"].mean()
        if "Amount" in df.columns
        else 0
    )

    highest_amount = (
        df["Amount"].max()
        if "Amount" in df.columns
        else 0
    )

    return {
        "Total Transactions": total_transactions,
        "Fraud Transactions": total_fraud,
        "Fraud Rate": round(fraud_rate, 2),
        "Total Amount": round(total_amount, 2),
        "Average Amount": round(average_amount, 2),
        "Highest Amount": round(highest_amount, 2)
    }