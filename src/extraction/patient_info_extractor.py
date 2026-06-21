import re

def extract_patient_info(text):

    patient_name = "Unknown"
    age = "Unknown"

    name_match = re.search(
        r"(?:Patient Name|Name)\s*[:\-]?\s*([A-Za-z ]+)",
        text,
        re.IGNORECASE
    )

    age_match = re.search(
        r"Age\s*[:\-]?\s*(\d+)",
        text,
        re.IGNORECASE
    )

    if name_match:
        patient_name = name_match.group(1).strip()

    if age_match:
        age = age_match.group(1).strip()

    return patient_name, age