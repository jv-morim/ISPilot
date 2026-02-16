import pdfplumber
import os
from pathlib import Path
from extract_text import extract_text
import json

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "raw_pdf"


def pdf_to_list(files_dir):
    documents = []

    for file in os.listdir(files_dir):
        dir = DATA_DIR / file
        extract = extract_text(dir)
        
        documents.append({
                "file": file,
                "content": extract
            })
            
    

    return documents
    



