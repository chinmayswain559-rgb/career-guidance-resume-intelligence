"""Resume parser: validates a PDF and extracts its text with PyMuPDF."""
import os
import fitz  # PyMuPDF

MAX_SIZE_MB = 10


def validate_pdf(path):
    """Check the file exists, is a .pdf, is not too big and can be opened."""
    if not path or not os.path.isfile(path):
        raise ValueError("File not found: " + str(path))
    if not path.lower().endswith(".pdf"):
        raise ValueError("Only PDF resumes are supported (file must end with .pdf)")
    if os.path.getsize(path) > MAX_SIZE_MB * 1024 * 1024:
        raise ValueError("File is too large (max " + str(MAX_SIZE_MB) + " MB)")
    return True


def extract_text_from_pdf(path):
    """Return all text of the PDF as one string."""
    validate_pdf(path)
    try:
        doc = fitz.open(path)
    except Exception as e:
        raise ValueError("Could not open the PDF: " + str(e))
    text = "\n".join(page.get_text() for page in doc)
    doc.close()
    if len(text.strip()) < 30:
        raise ValueError("No readable text found. The PDF may be a scanned image.")
    return text


def read_text_file(path):
    """Read a job description from a .txt file."""
    if not path or not os.path.isfile(path):
        raise ValueError("File not found: " + str(path))
    with open(path, encoding="utf-8", errors="ignore") as f:
        return f.read()
