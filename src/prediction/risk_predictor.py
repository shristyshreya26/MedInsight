import joblib
import pandas as pd

model = joblib.load(
    "models/risk_prediction_model.pkl"
)

def predict_risk(report_data):
    features = pd.DataFrame([{
        "Hemoglobin": report_data.get("Hemoglobin", 0),
        "WBC": report_data.get("WBC", 0),
        "RBC": report_data.get("RBC", 0),
        "Platelets": report_data.get("Platelets", 0),
        "Total_Cholesterol": report_data.get("Total_Cholesterol", 0),
        "HDL": report_data.get("HDL", 0),
        "LDL": report_data.get("LDL", 0),
        "Triglycerides": report_data.get("Triglycerides", 0),
        
        "HbA1c": report_data.get("HbA1c", 0),
    
        "Vitamin_D": report_data.get("Vitamin_D", 0),
        "TSH": report_data.get("TSH", 0),
        

   
    
    
    }])
    
    features = features[[
        "Hemoglobin",
        "WBC",
        "RBC",
        "Platelets",
        "Total_Cholesterol",
        "HDL",
        "LDL",
        "Triglycerides",
        "HbA1c",
        "Vitamin_D",
        "TSH"
    ]]

    prediction = model.predict(features)[0]

    return prediction
    