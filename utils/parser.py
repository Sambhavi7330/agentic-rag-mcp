import pdfplumber
import pandas as pd
from docx import Document
from pptx import Presentation

def parse_file(filepath):
    if filepath.endswith(".pdf"):
        return parse_pdf(filepath)
    elif filepath.endswith(".csv"):
        return parse_csv(filepath)
    elif filepath.endswith(".docx"):
        return parse_docx(filepath)
    elif filepath.endswith(".pptx"):
        return parse_ppt(filepath)
    else:
        return open(filepath, "r", encoding="utf-8").read()

def parse_pdf(path):
    text = ""
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text

def parse_csv(path):
    df = pd.read_csv(path)
    return df.astype(str).apply(lambda x: " ".join(x), axis=1).str.cat(sep="\n")

def parse_docx(path):
    doc = Document(path)
    return "\n".join([p.text for p in doc.paragraphs])

def parse_ppt(path):
    prs = Presentation(path)
    text = ""
    for slide in prs.slides:
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                text += shape.text + "\n"
    return text