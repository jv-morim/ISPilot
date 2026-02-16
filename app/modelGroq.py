from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

def modelGroq():
    groq=ChatGroq(model_name='llama-3.1-8b-instant',
                temperature=0.2
                )
    return groq

