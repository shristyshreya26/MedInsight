import re

def extract_hba1c_parameters(text):

    data = {}

    hba1c = re.search(
        r'HbA1c\s*:\s*([\d\.]+)',
        text,
        re.IGNORECASE
    )

    data["HbA1c"] = (
        float(hba1c.group(1))
        if hba1c else None
    )

    return data