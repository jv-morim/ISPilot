# ISPilot 🤖  
**Assistente de Suporte Técnico para Telecomunicações e Serviços de Internet**

ISPilot é um chatbot de atendimento técnico desenvolvido em **Python**, utilizando **LLMs via LangChain**, com foco em **suporte técnico de primeiro nível (N1)** para provedores de Internet e Telecom.

O projeto simula um agente de atendimento capaz de:

- ✅ Entender problemas comuns de conectividade  
- ✅ Manter contexto conversacional durante o atendimento  
- ✅ Fornecer orientações técnicas iniciais de forma objetiva  
- ✅ Permanecer estritamente dentro do domínio de Telecom e ISP  
- ✅ Encerrar sessões de atendimento de forma controlada  

---

## 🚀 Motivação do Projeto

Este projeto surgiu a partir da minha observação pessoal da **grande quantidade de chamados no setor de Telecom** relacionados a problemas simples, que geralmente seguem **diretrizes pré-definidas** e poderiam ser resolvidos de forma autônoma pelo usuário.

Esse cenário acaba consumindo tempo dos agentes N1, que poderiam estar focados em casos mais complexos.

A partir disso, o projeto teve como objetivos:

- Estudar a **arquitetura de agentes conversacionais**  
- Aplicar conceitos modernos de **LLMs, prompt engineering e memória**  
- Construir um projeto prático e realista para meu **portfólio pessoal**  

---

## 🧩 Arquitetura e Tecnologias

- **Python 3.12**  
- **LangChain** (Core e Community)  
- **LLMs** (Groq e OpenAI, com arquitetura desacoplada)  
- **InMemoryChatMessageHistory** para manutenção do contexto conversacional  
- **RunnableWithMessageHistory** para gerenciamento de sessões de chat  
- **InMemoryCache** para cache de respostas do modelo  
- **Prompt externo (.txt)** para facilitar manutenção, testes e evolução do comportamento do agente  
- **Pinecone** para armazenamento vetorial de embeddings de SOPs  
- **Estrutura de RAG (Retrieval-Augmented Generation)** integrada para trazer contexto técnico relevante ao modelo  

---

## 🧠 Novidades no ISPilot - atualização V2 - Fev 2026

Agora o ISPilot conta com:

1. **Base de conhecimento com SOPs (PDFs)**  
   - Os PDFs foram tratados via processos em Python e convertidos em **embeddings**, armazenados no **Pinecone**.  
   - Cada SOP contém instruções de suporte técnico estruturadas para orientar o modelo.

2. **RAG integrado ao modelo**  
   - Antes de gerar a resposta, o ISPilot busca o contexto mais relevante da base de SOPs.  
   - O conteúdo recuperado é injetado no **prompt** junto com o histórico da conversa.  
   - Isso garante **respostas mais precisas e padronizadas**, mantendo fidelidade aos procedimentos operacionais.

3. **Contexto conversacional com cache**  
   - O histórico da conversa continua sendo armazenado em memória.  
   - O modelo combina o histórico + contexto recuperado do Pinecone para fornecer **respostas coerentes e contínuas**.  

---

## 📁 Estrutura do Projeto

```text
ISPilot/
│
├── app/
│   ├── embedding_model_hf.py        # Modelo local Hugging Face para transformação de inputs do usuário em embeddings
│   ├── main.py                      # Entrada principal do modelo, agora com RAG
│   ├── modelGroq.py                 # Wrapper do Groq
│   ├── modelOpenai.py               # Wrapper da OpenAI - Ainda inativa no projeto
│   ├── retriever.py                 # Estrutura de recuperação de dados no Pinecone
├── data/
│   ├── raw_pdf/                     # Simplesmente PDFs com instruções técnicas para o modelo
│   ├── extract_text.py              # Function para extração de texto dos pdfs usando pdfplumber
│   ├── pdf_to_list.py               # Function para extração de texto dos pdfs em massa do Dir especificado
│   ├── pdf_to_pc.py                 # Gera embeddings e realiza upsert no Pinecone
├── readme.md
├── prompt_base.txt                  # Prompt central do modelo
├── requirements.txt  

