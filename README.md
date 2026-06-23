# 🩺 MedInsight – Personal Medical Intelligence Platform

## Overview

MedInsight is an AI-powered healthcare intelligence platform designed to simplify the understanding of medical reports. The platform analyzes various health reports, extracts key medical parameters, predicts overall health risk levels using machine learning, and provides patient-friendly health insights through an interactive dashboard.

The goal of MedInsight is to bridge the gap between complex medical reports and patient understanding by transforming raw health data into meaningful, actionable information.

---

## 📸 Application Preview

### Home Page
![Home Page](assets/screenshots/homepage.png)

### Medical Parameter Extraction
![Extraction](assets/screenshots/extraction.png)

### Health Risk Prediction and AI Health Summary
![Risk Prediction](assets/screenshots/risk_prediction_summary.png)

### Trend Analysis
![Trend Analysis](assets/screenshots/trend_analysis.png)

### Patient History
![Patient History](assets/screenshots/patient_history.png)

---

## Features

### 📄 Multi-Report Support

MedInsight currently supports:

* Complete Blood Count (CBC) Reports
* Thyroid Function Reports
* Lipid Profile Reports
* HbA1c Reports
* Vitamin D Reports
* Master Health Reports

---

### 🔍 OCR-Based Report Processing

* Extracts information from uploaded PDF medical reports
* Processes both digital and scanned reports
* Converts unstructured medical documents into analyzable data

---

### 🧠 Automated Medical Parameter Extraction

Automatically identifies and extracts critical health indicators such as:

* Hemoglobin
* White Blood Cell Count (WBC)
* Red Blood Cell Count (RBC)
* Platelets
* Total Cholesterol
* HDL
* LDL
* Triglycerides
* HbA1c
* TSH
* Vitamin D

---

### ⚠️ Machine Learning Risk Assessment

A Random Forest classifier analyzes extracted health parameters and categorizes the patient's overall health risk into:

* 🟢 Low Risk
* 🟡 Medium Risk
* 🔴 High Risk

The prediction is based on patterns learned from a structured healthcare dataset containing multiple clinical parameters.

---

### 📈 Trend Analysis

Tracks changes in medical parameters over time and visualizes patient health progression through interactive charts.

Examples include:

* Hemoglobin Trends
* Cholesterol Trends
* HbA1c Trends
* Thyroid Trends
* Vitamin D Trends

---

### 👤 Patient History Management

* Maintains historical health records
* Links reports belonging to the same patient
* Enables longitudinal health monitoring

---

### 📝 Patient-Friendly Health Summary

Generates simplified explanations of report findings and abnormal parameters, helping users better understand their health status.

---

## Machine Learning Pipeline

```text
Medical Report
       │
       ▼
OCR Processing
       │
       ▼
Medical Parameter Extraction
       │
       ▼
Feature Engineering
       │
       ▼
Random Forest Risk Classification
       │
       ▼
Health Risk Level Prediction
       │
       ▼
Patient Summary & Trend Analysis
```

---

## Tech Stack

### Frontend

* Streamlit

### Machine Learning

* Scikit-learn
* Random Forest Classifier

### OCR & Document Processing

* EasyOCR
* PDFPlumber
* OpenCV

### Data Processing

* Pandas
* NumPy

### Data Visualization

* Plotly

### Model Persistence

* Joblib

---

## Project Structure

```text
MedInsight/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── assets/
│   └── screenshots/
│
├── data/
│   └── patient_history/
│       └── history.csv
│
├── models/
│   └── risk_prediction_model.pkl
│
├── notebooks/
│   ├── model_training.ipynb
│   ├── dataset_generation.ipynb
│   └── experimentation.ipynb
│
├── src/
│   ├── extraction/
│   ├── history/
│   ├── ocr/
│   ├── prediction/
│   ├── reports/
│   └── visualization/
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/MedInsight.git
cd MedInsight
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

## Usage

1. Upload a supported medical report.
2. MedInsight extracts relevant medical parameters.
3. The machine learning model predicts the patient's health risk level.
4. A patient-friendly summary is generated.
5. Historical reports are stored and visualized for trend analysis.

---

## Future Improvements

* Explainable AI (XAI) for risk prediction interpretation
* Advanced Medical Entity Recognition
* Multi-user authentication system
* Cloud database integration
* Personalized health recommendations
* Mobile application support

---

## Author

**Shristy Shreya**

Electronics & Communication Engineering
Birla Institute of Technology, Mesra

Interests:

* Machine Learning
* NLP
* Data Analytics
* Intelligent Systems

---

## Disclaimer

This project is intended for educational and research purposes only. It is not a substitute for professional medical advice, diagnosis, or treatment.
