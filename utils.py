import re, os
import spacy
from PyPDF2 import PdfReader

# Load NLP model for PII Redaction
try:
    nlp = spacy.load("en_core_web_sm")
except:
    nlp = None

def redact_pii(text: str) -> str:
    """Masks names and locations to ensure bias-free screening."""
    if not nlp: return text
    doc = nlp(text)
    redacted_text = text
    # Mask PERSON and GPE (Geopolitical Entity/Location)
    for ent in reversed(doc.ents):
        if ent.label_ in ["PERSON", "GPE"]:
            redacted_text = redacted_text[:ent.start_char] + "[REDACTED]" + redacted_text[ent.end_char:]
    return redacted_text

def clean_text(text: str) -> str:
    """Standard text cleaning for semantic matching."""
    text = text.lower()
    text = re.sub(r"[^a-z\s]", " ", text)
    return " ".join(text.split())

def extract_text_from_pdf(pdf_path: str) -> str:
    """Extracts raw text from a PDF file."""
    text = ""
    try:
        reader = PdfReader(pdf_path)
        for page in reader.pages:
            content = page.extract_text()
            if content: text += content + " "
    except Exception as e:
        print(f"Error reading {pdf_path}: {e}")
    return text