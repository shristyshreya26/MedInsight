from pdf2image import convert_from_path
import easyocr

reader = easyocr.Reader(['en'])

POPPLER_PATH = r"C:\poppler\Library\bin"

def extract_text_from_pdf(pdf_path):

    pages = convert_from_path(
        pdf_path,
        poppler_path=POPPLER_PATH
    )

    temp_image = "temp.jpg"

    pages[0].save(
        temp_image,
        "JPEG"
    )

    results = reader.readtext(temp_image)

    text = ""

    for result in results:
        text += result[1] + "\n"

    return text