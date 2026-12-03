
import re

def clean_text(text):
    """
    Clean and normalize extracted resume text.
    """

    text = text.lower()

    text = re.sub(r'\s+', ' ', text)

    text = text.strip()

    return text
