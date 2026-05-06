import PyPDF2
from ..utils.text_cleaner import clean_text


def extract_text_from_pdf(file_obj):
    file_obj.seek(0)
    reader = PyPDF2.PdfReader(file_obj)
    pages = []

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            pages.append(page_text)

    raw_text = ' '.join(pages).strip()
    if not raw_text:
        raise ValueError('Uploaded PDF contains no readable text.')

    return clean_text(raw_text)
