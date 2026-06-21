import re

def extract_thyroid_parameters(text):

    data = {}

    tsh = re.search(
        r'TSH:\s*([\d\.]+)',
        text,
        re.IGNORECASE
    )

    t3 = re.search(
        r'T3:\s*([\d\.]+)',
        text,
        re.IGNORECASE
    )

    t4 = re.search(
        r'T4:\s*([\d\.]+)',
        text,
        re.IGNORECASE
    )

    data["TSH"] = (
        float(tsh.group(1))
        if tsh else None
    )

    data["T3"] = (
        float(t3.group(1))
        if t3 else None
    )

    data["T4"] = (
        float(t4.group(1))
        if t4 else None
    )

    return data