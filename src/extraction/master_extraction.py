from src.extraction.cbc_extraction import extract_cbc_parameters
from src.extraction.thyroid_extraction import extract_thyroid_parameters
from src.extraction.vitd_extraction import extract_vitamin_d_parameters
from src.extraction.hba1c_extraction import extract_hba1c_parameters
from src.extraction.lipid_extraction import extract_lipid_parameters

def extract_master_report(text):

    data = {}

    data.update(
        extract_cbc_parameters(text)
    )

    data.update(
        extract_thyroid_parameters(text)
    )

    data.update(
        extract_vitamin_d_parameters(text)
    )

    data.update(
        extract_hba1c_parameters(text)
    )

    data.update(
        extract_lipid_parameters(text)
    )

    return data