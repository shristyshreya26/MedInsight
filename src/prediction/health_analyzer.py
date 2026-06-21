def analyze_health_report(data):

    findings = []

    if (
        data.get("Hemoglobin")
        and data["Hemoglobin"] < 13
    ):
        findings.append(
            "Low Hemoglobin"
        )

    if (
        data.get("TSH")
        and data["TSH"] > 4.5
    ):
        findings.append(
            "High TSH"
        )

    if (
        data.get("Vitamin_D")
        and data["Vitamin_D"] < 20
    ):
        findings.append(
            "Vitamin D Deficiency"
        )

    if (
        data.get("HbA1c")
        and data["HbA1c"] > 6.5
    ):
        findings.append(
            "Diabetic Range HbA1c"
        )

    if (
        data.get("LDL")
        and data["LDL"] > 130
    ):
        findings.append(
            "High LDL Cholesterol"
        )

    return findings