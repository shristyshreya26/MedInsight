def generate_advanced_summary(report_data):

    summary_points = []

    # CBC

    hemoglobin = report_data.get("Hemoglobin")

    if hemoglobin is not None:

        if hemoglobin < 13:

            summary_points.append(
                "Hemoglobin levels are below the normal range, which may indicate anemia."
            )

    # Thyroid

    tsh = report_data.get("TSH")

    if tsh is not None:

        if tsh > 4.5:

            summary_points.append(
                "TSH levels are elevated, which may suggest hypothyroidism."
            )

        elif tsh < 0.4:

            summary_points.append(
                "TSH levels are low, which may suggest hyperthyroidism."
            )

    # Vitamin D

    vitamin_d = report_data.get("Vitamin_D")

    if vitamin_d is not None:

        if vitamin_d < 20:

            summary_points.append(
                "Vitamin D levels indicate deficiency."
            )

        elif vitamin_d < 30:

            summary_points.append(
                "Vitamin D levels are insufficient."
            )

    # HbA1c

    hba1c = report_data.get("HbA1c")

    if hba1c is not None:

        if hba1c >= 6.5:

            summary_points.append(
                "HbA1c is in the diabetic range."
            )

        elif hba1c >= 5.7:

            summary_points.append(
                "HbA1c is in the prediabetic range."
            )

    # Lipid Profile

    ldl = report_data.get("LDL")

    if ldl is not None:

        if ldl > 130:

            summary_points.append(
                "LDL cholesterol is elevated, increasing cardiovascular risk."
            )

    # Normal Report

    if len(summary_points) == 0:

        return (
            "All major health parameters appear to be within normal limits."
        )

    return " ".join(summary_points)