# pip install pymupdf
# pip install PyPDF2

import fitz  # PyMuPDF for accuracy

def pymupdf(file_path):
    doc = fitz.open(file_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text

import PyPDF2 #simple but less accurate

def pypdf(file_path):
    with open(file_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        text = ''
        for page in reader.pages:
            text += page.extract_text()
    return text,text.split(" ")
