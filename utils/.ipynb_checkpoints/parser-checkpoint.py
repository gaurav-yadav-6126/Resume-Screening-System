import fitz  # PyMuPDF
import docx


def extract_pdf_text(uploaded_file):
    """
    Extract text from PDF file
    """

    text = ""

    try:
        pdf = fitz.open(stream=uploaded_file.read(), filetype="pdf")

        for page in pdf:
            text += page.get_text()

        pdf.close()

    except Exception as e:
        print("PDF Error:", e)

    return text


def extract_docx_text(uploaded_file):
    """
    Extract text from DOCX file
    """

    text = ""

    try:

        document = docx.Document(uploaded_file)

        for para in document.paragraphs:
            text += para.text + "\n"

    except Exception as e:

        print("DOCX Error:", e)

    return text


def extract_txt_text(uploaded_file):
    """
    Extract text from TXT file
    """

    try:

        return uploaded_file.read().decode("utf-8")

    except Exception as e:

        print("TXT Error:", e)

        return ""