def analyze_thyroid(report_data):

    tsh = report_data.get("TSH")

    if tsh is None:
        return "Unable to determine thyroid status."

    if tsh > 4.5:
        return (
            "Elevated TSH may indicate "
            "hypothyroidism."
        )

    elif tsh < 0.4:
        return (
            "Low TSH may indicate "
            "hyperthyroidism."
        )

    return (
        "TSH level appears within "
        "the normal range."
    )