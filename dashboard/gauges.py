import plotly.graph_objects as go


# =====================================================
# Fraud Probability Gauge
# =====================================================

def fraud_probability_gauge(probability):

    value = float(probability) * 100

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=value,

            number={
                "suffix": "%",
                "font": {"size": 42}
            },

            title={
                "text": "<b>Fraud Probability</b>",
                "font": {"size": 24}
            },

            gauge={

                "axis": {
                    "range": [0, 100],
                    "tickwidth": 2
                },

                "bar": {
                    "thickness": 0.35
                },

                "steps": [

                    {
                        "range": [0, 20],
                        "color": "#00E676"
                    },

                    {
                        "range": [20, 40],
                        "color": "#64DD17"
                    },

                    {
                        "range": [40, 60],
                        "color": "#FFD600"
                    },

                    {
                        "range": [60, 80],
                        "color": "#FF9100"
                    },

                    {
                        "range": [80, 100],
                        "color": "#FF1744"
                    }

                ],

                "threshold": {

                    "line": {
                        "color": "white",
                        "width": 5
                    },

                    "value": value

                }

            }

        )
    )

    fig.update_layout(
        template="plotly_dark",
        height=380,
        margin=dict(l=30, r=30, t=60, b=20)
    )

    return fig


# =====================================================
# Risk Score Gauge
# =====================================================

def risk_score_gauge(risk):

    value = float(risk)

    fig = go.Figure(
        go.Indicator(

            mode="gauge+number",

            value=value,

            number={
                "suffix": "/100",
                "font": {"size": 42}
            },

            title={
                "text": "<b>Risk Score</b>",
                "font": {"size": 24}
            },

            gauge={

                "axis": {
                    "range": [0, 100]
                },

                "bar": {
                    "thickness": 0.35
                },

                "steps": [

                    {
                        "range": [0, 25],
                        "color": "#00E676"
                    },

                    {
                        "range": [25, 50],
                        "color": "#8BC34A"
                    },

                    {
                        "range": [50, 75],
                        "color": "#FFC107"
                    },

                    {
                        "range": [75, 90],
                        "color": "#FF9800"
                    },

                    {
                        "range": [90, 100],
                        "color": "#D50000"
                    }

                ],

                "threshold": {

                    "line": {
                        "color": "white",
                        "width": 5
                    },

                    "value": value

                }

            }

        )
    )

    fig.update_layout(
        template="plotly_dark",
        height=380,
        margin=dict(l=30, r=30, t=60, b=20)
    )

    return fig


# =====================================================
# Model Confidence Gauge
# =====================================================

def confidence_gauge(confidence):

    value = float(confidence) * 100

    fig = go.Figure(
        go.Indicator(

            mode="gauge+number",

            value=value,

            number={
                "suffix": "%",
                "font": {"size": 40}
            },

            title={
                "text": "<b>Model Confidence</b>",
                "font": {"size": 22}
            },

            gauge={

                "axis": {
                    "range": [0, 100]
                },

                "bar": {
                    "thickness": 0.30
                },

                "steps": [

                    {
                        "range": [0, 50],
                        "color": "#FF5252"
                    },

                    {
                        "range": [50, 70],
                        "color": "#FFD54F"
                    },

                    {
                        "range": [70, 85],
                        "color": "#81C784"
                    },

                    {
                        "range": [85, 100],
                        "color": "#00E676"
                    }

                ],

                "threshold": {

                    "line": {
                        "color": "white",
                        "width": 4
                    },

                    "value": value

                }

            }

        )
    )

    fig.update_layout(
        template="plotly_dark",
        height=380,
        margin=dict(l=30, r=30, t=60, b=20)
    )

    return fig


# =====================================================
# Risk Level Label
# =====================================================

def get_risk_level(score):

    score = float(score)

    if score < 20:
        return "🟢 SAFE"

    elif score < 40:
        return "🟢 LOW RISK"

    elif score < 60:
        return "🟡 MEDIUM RISK"

    elif score < 80:
        return "🟠 HIGH RISK"

    return "🔴 CRITICAL RISK"