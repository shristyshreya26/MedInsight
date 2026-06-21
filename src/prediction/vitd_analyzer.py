def analyze_vitamin_d(report_data):

    value = report_data.get("Vitamin_D")

    if value is None:
        return "Vitamin D value not found."

    if value < 20:
        return "Vitamin D Deficient"

    elif value < 30:
        return "Vitamin D Insufficient"

    return "Vitamin D Normal"