def detect_status(value, lower, upper):

    if value < lower:
        return "Low"

    elif value > upper:
        return "High"

    return "Normal"


def analyze_cbc(report_data):

    reference_ranges = {
        "Hemoglobin": (13.0, 17.0),
        "WBC": (4000, 11000),
        "RBC": (4.5, 5.9),
        "Platelets": (150000, 450000)
    }

    abnormalities = {}

    for parameter, value in report_data.items():

        if parameter not in reference_ranges:
            continue

        lower, upper = reference_ranges[parameter]

        abnormalities[parameter] = {
            "Value": value,
            "Status": detect_status(
                value,
                lower,
                upper
            )
        }

    return abnormalities