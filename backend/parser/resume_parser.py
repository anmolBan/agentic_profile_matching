import os
from parser.pdf_parser import parse_pdf
from parser.docx_parser import parse_docx


def parse_resume(file_path):
    ext = os.path.splitext(file_path)[1]

    if ext == ".pdf":
        return parse_pdf(file_path)

    elif ext == ".docx":
        return parse_docx(file_path)
    
    elif ext == ".txt":
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()

    else:
        raise ValueError("Unsupported file format")