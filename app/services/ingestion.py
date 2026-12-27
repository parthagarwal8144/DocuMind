
from pypdf import PdfReader
from typing import BinaryIO


def extract_text_from_pdf(file: BinaryIO) -> str:
    """
    Extract text from all pages of a PDF file.

    Args:
        file: A PDF file opened in binary mode.

    Returns:
        Extracted text as a single string.
    """

    reader = PdfReader(file)

    extracted_pages = []

    for page_number, page in enumerate(reader.pages, start=1):

        page_text = page.extract_text() or ""

        if page_text.strip():
            extracted_pages.append(page_text)

    return "\n\n".join(extracted_pages)
