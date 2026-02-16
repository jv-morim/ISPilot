from modelGroq import modelGroq
from retriever import retrieve_context

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

from langchain_core.globals import set_llm_cache
from langchain_community.cache import InMemoryCache


from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
ROOT_DIR = BASE_DIR.parent
prompt_path = ROOT_DIR / 'prompt_base.txt'

# Carrega o prompt base a partir de um arquivo externo .txt

def load_prompt(path: str) -> str:
    with open(path,'r',encoding='utf-8')as file:
        return file.read()
    
prompt_system = load_prompt(prompt_path)



# Utilizando o padrão mais atual do langchain com InMememoryChatMessageHistory + RunnableWithMessageHistory para manter contexto conversacional
#P arametro de session_id usado como id das sessões de chat
store={}

def session_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]


set_llm_cache(InMemoryCache())


prompt = ChatPromptTemplate.from_messages([
    ('system',prompt_system),
    ('system',"Contexto recuperado \n{context}"),
    ('placeholder','{history}'),
    ('user','{input}')
])

llm_model = modelGroq()

chain = prompt | llm_model | StrOutputParser()

chain_history = RunnableWithMessageHistory(
    chain,
    session_history,
    input_messages_key='input',
    history_messages_key='history'

)

print('''Olá, seja bem-vindo ao ISPilot, seu agente de atendimento especializado em suporte técnico em Telecomunicações e Serviços de internet
Para iniciar seu atendimento, me diga qual problema está enfrentando?''')

while True:
    user_input = input('Você: ')
    if user_input.lower() in ['sair', 'exit']:
        print('Chat encerrado!')
        break

    # Recupera informações do Pinecone - Dados vetoriais (Embeddings)
    context = retrieve_context(user_input)

    response = chain_history.invoke(
        {
            'input': user_input,
            'context': context if context else "Nenhum contexto técnico encontrado."
        },
        config={'configurable': {'session_id': 'ispilot-session'}}
)
    print(f'Bot: {response}\n','Para encerrar a conversa, digite "Sair"')

