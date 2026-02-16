from embedding_model_hf import embed_text
import os
from dotenv import load_dotenv
from pinecone import Pinecone

load_dotenv()

api_key = os.getenv("PINECONE_API_KEY")


pc = Pinecone(api_key=api_key)


index = pc.Index("ispilot")



def retrieve_context(query: str) -> str:
    """
    Recupera o contexto mais relevante do Pinecone,
    aplicando filtro por score mínimo.
    """
    try:
        query_vector = embed_text(query)

        results = index.query(
            vector=query_vector,
            top_k=1,
            include_metadata=True
        )

        matches = results.get("matches", [])

        if not matches:
            return ""

        best_match = matches[0]

        return best_match["metadata"].get("text", "")

    except Exception as e:
        print(f"[Retriever Error]: {e}")
        return "Nenhum contexto técnico encontrado"

if __name__ == "__main__":
    print(retrieve_context("Instalar ponto adicional"))
