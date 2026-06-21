def analyze_hba1c(report_data):

    value = report_data.get("HbA1c")

    if value is None:
        return "HbA1c value not found."

    if value < 5.7:
        return "Normal"

    elif value < 6.5:
        return "Prediabetes"

    return "Diabetes"