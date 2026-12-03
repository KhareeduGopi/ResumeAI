import pymupdf


def extract_text_from_pdf(pdf_path):
    """
    Extract text from all pages of a PDF resume.
    """

    document = pymupdf.open(pdf_path)

    text = ""

    for page in document:
        text += page.get_text()

    document.close()

    return text