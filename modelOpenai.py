from dotenv import load_dotenv
from langchain_openai import ChatOpenAI 

load_dotenv()

def modelOpenai():
    chatgpt = ChatOpenAI(model_name = 'gpt-5-mini-2025-08-07',
                        temperature=0.0,
                        max_tokens=500,
                        timeout=60,
                        max_retries=2
                        )
    return chatgpt

