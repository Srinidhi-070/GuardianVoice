# src/preprocess.py
import re

def normalize_text(text: str) -> str:
    """
    Lowercase, mask long digit sequences, replace common long phrases,
    remove punctuation (but keep <NUM> token), collapse spaces.
    """
    if not text:
        return ""
    txt = text.lower()
    # normalize common phrases to single tokens
    txt = re.sub(r'\bone time password\b', 'otp', txt)
    txt = re.sub(r'\b(one|two|three|four|five|six|seven|eight|nine|zero)\b', lambda m: m.group(0), txt)
    # mask long numeric sequences (e.g., account numbers)
    txt = re.sub(r'\d{4,}', '<NUM>', txt)
    # remove punctuation except our <NUM> token
    txt = re.sub(r'(?!<NUM>)[^\w\s<>]', ' ', txt)
    txt = re.sub(r'\s+', ' ', txt).strip()
    return txt
