def calculate_risk(abnormalities):

    risk_weights = {
        "Hemoglobin": 25,
        "RBC": 20,
        "WBC": 20,
        "Platelets": 15
    }

    score = 0

    for parameter, details in abnormalities.items():

        if details["Status"] != "Normal":
            score += risk_weights.get(
                parameter,
                0
            )

    if score < 25:
        level = "Low Risk"

    elif score < 50:
        level = "Medium Risk"

    else:
        level = "High Risk"

    return score, level