import re


def normalize_whitespace(text):
    return re.sub(r'\s+', ' ', text).strip()


def clean_text(text):
    if not text:
        return ''

    text = str(text)
    text = text.replace('\r', ' ').replace('\n', ' ').lower()
    text = re.sub(r'[^a-z0-9\s\-\+\.#]', ' ', text)
    return normalize_whitespace(text)
