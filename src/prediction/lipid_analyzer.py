def analyze_lipid_profile(report_data):

    findings = []

    total = report_data.get(
        "Total_Cholesterol"
    )

    hdl = report_data.get(
        "HDL"
    )

    ldl = report_data.get(
        "LDL"
    )

    trig = report_data.get(
        "Triglycerides"
    )

    if total and total > 200:
        findings.append(
            "High Total Cholesterol"
        )

    if ldl and ldl > 130:
        findings.append(
            "High LDL"
        )

    if hdl and hdl < 40:
        findings.append(
            "Low HDL"
        )

    if trig and trig > 150:
        findings.append(
            "High Triglycerides"
        )

    if len(findings) == 0:

        return (
            "Lipid profile appears "
            "within acceptable limits."
        )

    return findings