import re

def extract_lipid_parameters(text):

    data = {}

    total_cholesterol = re.search(
        r'Total\s*Cholesterol\s*:\s*([\d\.]+)',
        text,
        re.IGNORECASE
    )

    hdl = re.search(
        r'HDL\s*:\s*([\d\.]+)',
        text,
        re.IGNORECASE
    )

    ldl = re.search(
        r'LDL\s*:\s*([\d\.]+)',
        text,
        re.IGNORECASE
    )

    triglycerides = re.search(
        r'Triglycerides\s*:\s*([\d\.]+)',
        text,
        re.IGNORECASE
    )

    data["Total_Cholesterol"] = (
        float(total_cholesterol.group(1))
        if total_cholesterol else None
    )

    data["HDL"] = (
        float(hdl.group(1))
        if hdl else None
    )

    data["LDL"] = (
        float(ldl.group(1))
        if ldl else None
    )

    data["Triglycerides"] = (
        float(triglycerides.group(1))
        if triglycerides else None
    )

    return data