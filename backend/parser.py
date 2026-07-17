from pypdf import PdfReader
from docx import Document


def extract_text(file_path):
    """
    Extract text from PDF or DOCX files.
    """

    if file_path.endswith(".pdf"):

        reader = PdfReader(file_path)

        text = ""

        for page in reader.pages:
            text += page.extract_text()

        return text

    elif file_path.endswith(".docx"):

        doc = Document(file_path)

        text = ""

        for para in doc.paragraphs:
            text += para.text + "\n"

        return text

    else:
        return ""