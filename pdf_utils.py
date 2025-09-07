import pdfplumber
import os

def extract_text_from_pdf(pdf_path):
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"File not found {pdf_path}")
    
    all_text=[]
    with pdfplumber.open(pdf_path) as pdf:
        for i,pages in enumerate(pdf.pages):
            text=pages.extract_text()

            if text:
                all_text.append(text)
            else:
                print(f"Warning: No text found on page {i+1}")

    return "\n".join(all_text).strip()