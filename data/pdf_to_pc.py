import json
import os
from dotenv import load_dotenv
from pathlib import Path
from sentence_transformers import SentenceTransformer
from pinecone import Pinecone
from pdf_to_list import pdf_to_list


DATA_DIR = Path(__file__).resolve().parent
PDF_DIR = DATA_DIR / "raw_pdf"
BASE_DIR = DATA_DIR.parent
ENV_DIR = BASE_DIR / ".env"

load_dotenv(ENV_DIR)


# Configurações do Pinecone
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_INDEX = "ispilot"

# Conexão com client Pinecone
pc = Pinecone(api_key=PINECONE_API_KEY)
index = pc.Index("ispilot")

# Usar função criada anteriormente de extração de texto de PDFs
docs = pdf_to_list(PDF_DIR)

# Modelo de Embbeding Local - Usando bibliteca do Hugging Face
model = SentenceTransformer("all-MiniLM-L6-v2",device="cpu")

# Geração e envio para PC

vectors = []

for doc in docs:
    content = doc["content"]
    embedding = model.encode(doc["content"]).tolist()

    vectors.append({
        "id": doc["file"],
        "values": embedding,
        "metadata": {
            "file": doc["file"],
            "text": content
        }
    })

index.upsert(vectors=vectors)

print("Embbedings enviados com sucesso!")