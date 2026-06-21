import re
def extract_cbc_parameters(text):

    data = {}

    hb = re.search(
        r'Hemoglobin:\s*([\d\.]+)',
        text,
        re.IGNORECASE
    )

    wbc = re.search(
        r'WBC:\s*(\d+)',
        text,
        re.IGNORECASE
    )

    rbc = re.search(
        r'RBC:\s*([\d\.]+)',
        text,
        re.IGNORECASE
    )

    platelets = re.search(
        r'Platelets:\s*(\d+)',
        text,
        re.IGNORECASE
    )

    data["Hemoglobin"] = (
        float(hb.group(1))
        if hb else None
    )

    data["WBC"] = (
        int(wbc.group(1))
        if wbc else None
    )

    data["RBC"] = (
        float(rbc.group(1))
        if rbc else None
    )

    data["Platelets"] = (
        int(platelets.group(1))
        if platelets else None
    )

    return data