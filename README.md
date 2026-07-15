# 💳 AI Credit Card Fraud Detection System

An end-to-end **Machine Learning + FastAPI + Streamlit** based fraud detection platform that predicts suspicious credit card transactions in real time with risk scoring, explainable AI, analytics dashboard, and automated reporting.

---

## 🚀 Project Overview

Financial fraud detection requires accurate prediction, fast response, and explainability. This project builds a production-style fraud detection system using Machine Learning models with a complete deployment architecture.

The system can:

* Detect fraudulent transactions
* Calculate fraud probability
* Generate risk scores
* Explain fraud reasons
* Provide interactive analytics
* Generate PDF fraud reports
* Support single and batch predictions
* Expose prediction APIs using FastAPI

---

# ✨ Features

## 🤖 Machine Learning

* Data preprocessing pipeline
* Feature engineering
* Model training and evaluation
* Fraud probability prediction
* Risk scoring system
* Model performance tracking

Models explored:

* Logistic Regression
* Random Forest
* XGBoost

---

## 📊 Interactive Dashboard

Built using Streamlit.

Features:

✅ Real-time fraud prediction
✅ Transaction analysis
✅ Risk gauge visualization
✅ Fraud statistics
✅ Merchant analysis
✅ Location analysis
✅ Batch CSV prediction
✅ Download prediction reports

---

## 🔍 Explainable AI (XAI)

The project includes explainability modules:

* SHAP based feature importance
* Transaction contribution analysis
* Feature impact visualization

Helps understand:

"Why was this transaction considered risky?"

---

## ⚡ FastAPI Backend

Production-style API architecture:

```
api/
│
├── app.py
├── routes.py
├── schemas.py
└── config.py
```

Available endpoints:

| Endpoint         | Description                   |
| ---------------- | ----------------------------- |
| `/`              | API status                    |
| `/health`        | Health check                  |
| `/predict`       | Single transaction prediction |
| `/batch_predict` | CSV batch prediction          |
| `/model_info`    | Model information             |

Swagger documentation:

```
http://127.0.0.1:8000/docs
```

---

# 🏗️ Project Structure

```
AI-Credit-Card-Fraud-Detection/

│
├── api/
│   ├── app.py
│   ├── routes.py
│   ├── schemas.py
│   └── config.py
│
├── dashboard/
│   ├── app.py
│   ├── analytics.py
│   ├── gauges.py
│   ├── shap_utils.py
│   ├── pdf_report.py
│   └── model_metrics.py
│
├── Data/
│   ├── raw/
│   ├── processed/
│   └── synthetic/
│
├── models/
│   ├── fraud_model.pkl
│   ├── preprocessor.pkl
│   └── model_metrics.json
│
├── notebooks/
│   ├── data_analysis.ipynb
│   ├── feature_engineering.ipynb
│   ├── model_training.ipynb
│   └── explainability.ipynb
│
├── reports/
│   ├── evaluation_report.txt
│   ├── feature_importance.csv
│   └── fraud_report.pdf
│
├── src/
│   ├── train_model.py
│   ├── predict.py
│   ├── preprocessing.py
│   ├── risk_score.py
│   └── fraud_rules.py
│
├── README.md
└── requirements.txt
```

---

# 🛠️ Tech Stack

## Programming

* Python

## Machine Learning

* Scikit-Learn
* XGBoost
* Pandas
* NumPy

## Backend

* FastAPI
* Uvicorn
* Pydantic

## Frontend Dashboard

* Streamlit
* Plotly

## Explainability

* SHAP

## Reporting

* ReportLab

---

# 📂 Dataset

The project uses a synthetic banking transaction dataset containing:

Features:

* Transaction Amount
* Transaction Hour
* Merchant
* Location
* Device Type
* Card Type
* International Transaction
* Weekend Transaction
* Previous Fraud History

Target:

```
Fraud
```

---

# ⚙️ Installation

Clone repository:

```bash
git clone <your-repository-link>
```

Open project folder:

```bash
cd Card-Fraud-Detection
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Application

## Start FastAPI Server

```bash
python -m uvicorn api.app:app --reload
```

API runs at:

```
http://127.0.0.1:8000
```

---

## Start Streamlit Dashboard

Open another terminal:

```bash
python -m streamlit run dashboard/app.py
```

Dashboard:

```
http://localhost:8501
```

---

# 🔮 Sample API Response

Example:

```json
{
 "prediction":"Genuine",
 "probability":0.33,
 "risk_score":33,
 "status":"LOW RISK",
 "reasons":[
    "International Transaction"
 ]
}
```

---

# 📈 Model Evaluation

The system generates:

* Accuracy
* Precision
* Recall
* F1 Score
* ROC-AUC
* Feature importance reports

---

# 📄 Reports Generated

The system can generate:

* Fraud prediction reports
* Feature importance reports
* Batch prediction CSV files
* PDF transaction reports

---

# 🎯 Future Improvements

* Cloud deployment
* Real banking transaction streaming
* Kafka based real-time pipeline
* MLOps monitoring
* Model retraining automation
* Docker deployment

---

# 👨‍💻 Author

**Jai Nandan**

B.Tech Computer Science Engineering

Interested in:

* Artificial Intelligence
* Machine Learning
* Data Science
* AI Engineering

---

# ⭐ Project Status

✅ Machine Learning Pipeline
✅ FastAPI Backend
✅ Streamlit Dashboard
✅ Explainable AI
✅ Analytics System
✅ PDF Reporting
✅ Batch Prediction

**Status: Production-style AI Fraud Detection System Completed**
