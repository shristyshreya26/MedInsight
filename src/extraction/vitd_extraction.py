import re

def extract_vitamin_d_parameters(text):

    data = {}

    vitamin_d = re.search(
        r'Vitamin\s*D\s*:\s*([\d\.]+)',
        text,
        re.IGNORECASE
    )

    data["Vitamin_D"] = (
        float(vitamin_d.group(1))
        if vitamin_d else None
    )

    return data