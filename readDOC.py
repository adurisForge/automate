# pip install python-docx
# pip install textract

from docx import Document

def read_docx(file_path):
    doc = Document(file_path)
    text = '\n'.join([para.text for para in doc.paragraphs])
    return text

import textract

def tract(file_path):
    text = textract.process(file_path).decode('utf-8')
    return text,text.split(" ")
