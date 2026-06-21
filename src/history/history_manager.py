import pandas as pd
import os
from datetime import datetime

HISTORY_FILE = "data/patient_history/history.csv"


def save_report(patient_name,age,report_type,report_data, summary):

    row = report_data.copy()
    row["Patient_Name"] = patient_name
    row["Age"] = age
    row["Report_Type"] = report_type

    row["Timestamp"] = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    row["Summary"] = summary

    df_new = pd.DataFrame([row])

    if os.path.exists(HISTORY_FILE):

        df_old = pd.read_csv(HISTORY_FILE)

        df = pd.concat(
            [df_old, df_new],
            ignore_index=True
        )

    else:

        df = df_new

    df.to_csv(
        HISTORY_FILE,
        index=False
    )


def load_history():

    if not os.path.exists(HISTORY_FILE):

        return pd.DataFrame()

    return pd.read_csv(HISTORY_FILE)