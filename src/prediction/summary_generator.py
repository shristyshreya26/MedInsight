def generate_summary(abnormalities):

    findings = []

    for parameter, details in abnormalities.items():

        if details["Status"] != "Normal":

            findings.append(
                f"{parameter} is {details['Status'].lower()}"
            )

    if len(findings) == 0:

        return (
            "All measured parameters "
            "are within normal range."
        )

    return (
        "The report indicates that "
        + ", ".join(findings)
        + "."
    )