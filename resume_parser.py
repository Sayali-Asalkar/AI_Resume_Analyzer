from pypdf import PdfReader
from docx import Document


def extract_text(file):
    """
    Extract text from PDF or DOCX resume.
    """

    filename = file.name.lower()

    if filename.endswith(".pdf"):

        pdf_reader = PdfReader(file)

        extracted_text = ""

        for page in pdf_reader.pages:
            text = page.extract_text()

            if text:
                extracted_text += text + "\n"

        return extracted_text

    elif filename.endswith(".docx"):

        document = Document(file)

        extracted_text = ""

        for paragraph in document.paragraphs:
            extracted_text += paragraph.text + "\n"

        return extracted_text

    else:
        raise ValueError("Unsupported file format. Upload PDF or DOCX.")
