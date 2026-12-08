import pdfplumber 
def extract_text(file_path):
    text=""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            tex=page.extract_text()
            if tex:
                text+=tex
    return text.strip()

