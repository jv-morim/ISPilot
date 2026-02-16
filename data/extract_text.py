import pdfplumber

def extract_text(file_path):

    with pdfplumber.open(file_path) as pdf:
        for pagina in pdf.pages:
            texto_pagina = pagina.extract_text()
            

    return texto_pagina