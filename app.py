import streamlit as st
import tempfile
import sys
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

sys.path.append(".")

from src.ocr.pdf_text_extractor import (extract_text_direct)

from src.extraction.cbc_extraction import (extract_cbc_parameters)

from src.prediction.abnormality_detector import (analyze_cbc)

from src.prediction.risk_scorer import (calculate_risk)

from src.prediction.summary_generator import (generate_summary)

from src.extraction.thyroid_extraction import (extract_thyroid_parameters)

from src.prediction.thyroid_analyzer import (analyze_thyroid)

from src.extraction.vitd_extraction import (extract_vitamin_d_parameters)

from src.prediction.vitd_analyzer import (analyze_vitamin_d)

from src.extraction.hba1c_extraction import (extract_hba1c_parameters)

from src.prediction.hba1c_analyzer import (analyze_hba1c)

from src.extraction.lipid_extraction import (extract_lipid_parameters)

from src.prediction.lipid_analyzer import (analyze_lipid_profile)

from src.prediction.advanced_summary_generator import ( generate_advanced_summary)

from src.extraction.master_extraction import (extract_master_report)

from src.prediction.health_analyzer import (analyze_health_report)

from src.history.history_manager import (save_report,load_history)

from src.prediction.risk_predictor import (predict_risk)

from src.extraction.patient_info_extractor import extract_patient_info

def plot_trend(
    history_df,
    column_name,
    title
):

    if (
        not history_df.empty
        and column_name in history_df.columns
    ):

        fig = px.line(
            history_df,
            x="Timestamp",
            y=column_name,
            markers=True,
            title=title
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


st.set_page_config(
    page_title="MedInsight",
    page_icon="🏥",
    layout="wide"
)

with st.sidebar:

    st.header("Modules")

    st.write("✅ OCR")

    st.write("✅ Entity Extraction")

    st.write("✅ Risk Scoring")

    st.write("✅ Analytics")


st.title("🏥 MedInsight")
st.caption(
    "AI-Powered Personal Medical Intelligence Platform"
)

report_type = st.selectbox(
    "Select Report Type",
    [
        "Master Health Report",
        "CBC",
        "Thyroid",
        "Vitamin D",
        "HbA1c",
        "Lipid"
    ]
)


uploaded_file = st.file_uploader(
    "Upload Medical Report",
    type=["pdf"]
)

if uploaded_file:

    try:

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as tmp_file:
    
            tmp_file.write(
                uploaded_file.read()
            )

            temp_pdf_path = tmp_file.name

        st.success(
            "Report Uploaded Successfully"
        )

        text = extract_text_direct(
            temp_pdf_path
        )
        patient_name, age = extract_patient_info(text)

        st.success(
            f"Patient Identified: {patient_name} (Age: {age})"
        )
        show_text = st.checkbox("Show OCR Output (Debug)")

        if show_text:

            st.text(text)
        
        if report_type == "Master Health Report":

            report_data = extract_master_report(text)
            risk_level = predict_risk(report_data)
            st.subheader(
                "ML Risk Prediction"
            )
            
            if risk_level == "High":
                st.error(
                    f"Risk Level: {risk_level}"
                )
            
            elif risk_level == "Medium":
                st.warning(
                    f"Risk Level: {risk_level}"
                )
            
            else:
                st.success(
                    f"Risk Level: {risk_level}"
                )

            findings = analyze_health_report(report_data)

            summary = generate_advanced_summary(report_data)

            save_report(patient_name,age,"Master Health Report",report_data,summary)

            st.subheader("Detected Findings")

            if "High" in str(findings):

                st.error(findings)
            
            elif "Medium" in str(findings):
            
                st.warning(findings)
            
            else:

                st.success(findings)

            st.subheader("AI Health Summary")

            st.success(summary)

            history_df = load_history()
            history_df = history_df[
                (history_df["Patient_Name"] == patient_name)
                &
                (history_df["Age"].astype(str) == str(age))
                 &
                (history_df["Report_Type"] == "Master Health Report")
    
            ]
            st.subheader("Patient History")
            master_cols = [
                "Patient_Name",
                "Age",
                "Timestamp",
                "Hemoglobin",
                "HbA1c",
                "Vitamin_D",
                "LDL",
                "TSH"
            ]
            
            st.dataframe(
                history_df[master_cols]
            )
            plot_trend(
                history_df,
                "Hemoglobin",
                "Hemoglobin Trend"
            )
            
            plot_trend(
                history_df,
                "Vitamin_D",
                "Vitamin D Trend"
            )
            
            plot_trend(
                history_df,
                "HbA1c",
                "HbA1c Trend"
            )
            
            plot_trend(
                history_df,
                "LDL",
                "LDL Trend"
            )
            
            plot_trend(
                history_df,
                "TSH",
                "TSH Trend"
            )

        elif report_type == "CBC":

            report_data = (extract_cbc_parameters(text))

            abnormalities = (analyze_cbc(report_data))

            st.subheader("Abnormality Analysis")

            st.json(abnormalities)

            abnormality_df = (pd.DataFrame(abnormalities).T)

            status_counts = (abnormality_df["Status"].value_counts())
            
            summary = (generate_summary(abnormalities))
            save_report(
                patient_name,
                age,
                "CBC",
                report_data,
                summary
            )

            st.subheader("AI Medical Summary")

            st.success(summary)

            history_df = load_history()
            history_df = history_df[
                (history_df["Patient_Name"] == patient_name)
                &
                (history_df["Age"].astype(str) == str(age))
                &
                (history_df["Report_Type"] == "CBC")
            ]

            st.subheader("Patient History")
            x=[
                "Timestamp",
                "Hemoglobin"
            
            ]
            st.dataframe(history_df[x])
            
            plot_trend(
                history_df,
                "Hemoglobin",
                "Hemoglobin Trend"
            )
            
                


        elif report_type == "Thyroid":

            report_data = (extract_thyroid_parameters(text))

            result = (analyze_thyroid(report_data))
            save_report(
                patient_name,
                age,
                "Thyroid",
                report_data,
                result
            )

            st.subheader("Analysis")

            st.success(result)

            history_df = load_history()

            history_df = history_df[
                (history_df["Patient_Name"] == patient_name)
                &
                (history_df["Age"].astype(str) == str(age))
                &
                (history_df["Report_Type"] == "Thyroid")
            ] 

            st.subheader("Patient History")
            y=[
                "Timestamp",
                "TSH"
            ]
            st.dataframe(history_df[y])
            
            plot_trend(
                history_df,
                "TSH",
                "TSH Trend"
            )


            
        elif report_type == "Vitamin D":

            report_data = (extract_vitamin_d_parameters(text))

            result = (analyze_vitamin_d(report_data))
            save_report(
                patient_name,
                age,
                "Vitamin D",
                report_data,
                result
            )

            st.subheader("Analysis")

            st.success(result)
            
            history_df = load_history()
            history_df = history_df[
                (history_df["Patient_Name"] == patient_name)
                &
                (history_df["Age"].astype(str) == str(age))
                &
                (history_df["Report_Type"] == "Vitamin D")
            ]

            st.subheader("Patient History")
            z=["Timestamp","Vitamin_D"]
            st.dataframe(history_df[z])
            plot_trend(
                history_df,
                "Vitamin_D",
                "Vitamin D Trend"
            )
                        
                        

        elif report_type == "HbA1c":

            report_data = (extract_hba1c_parameters(text))

            result = (analyze_hba1c(report_data))
            save_report(
                patient_name,
                age,
                "HbA1c",
                report_data,
                result
            )

            st.subheader("Analysis")

            st.success(result)
            
            history_df = load_history()
            history_df = history_df[
                (history_df["Patient_Name"] == patient_name)
                &
                (history_df["Age"].astype(str) == str(age))
                &
                (history_df["Report_Type"] == "HbA1c")
            ]
            st.subheader("Patient History")
            a=["Timestamp","HbA1c"]
            st.dataframe(history_df[a])
            plot_trend(
                history_df,
                "HbA1c",
                "HbA1c Trend"
            )
                            


        elif report_type == "Lipid":

            report_data = (extract_lipid_parameters(text))

            result = (analyze_lipid_profile(report_data))
            save_report(
                patient_name,
                age,
                "Lipid",
                report_data,
                result
            )

            st.subheader("Analysis")

            st.write(result)
            
            history_df = load_history()
            history_df = history_df[
                (history_df["Patient_Name"] == patient_name)
                &
                (history_df["Age"].astype(str) == str(age))
                &
                (history_df["Report_Type"] == "Lipid")
            ]

            st.subheader("Patient History")
            b=["Timestamp","LDL"]
            st.dataframe(history_df[b])
            plot_trend(
                history_df,
                "LDL",
                "LDL Trend"
            )

            
            
    except Exception as e:

        st.error(f"Error Processing Report: {e}")