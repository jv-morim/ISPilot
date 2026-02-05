# ISPilot 🤖  
**Assistente de Suporte Técnico para Telecomunicações e Serviços de Internet**

ISPilot é um chatbot de atendimento técnico desenvolvido em **Python**, utilizando **LLMs via LangChain**, com foco em **suporte técnico de primeiro nível (N1)** para provedores de Internet e Telecom.

O projeto simula um agente de atendimento capaz de:

- Entender problemas comuns de conectividade  
- Manter contexto conversacional durante o atendimento  
- Fornecer orientações técnicas iniciais de forma objetiva  
- Permanecer estritamente dentro do domínio de Telecom e ISP  
- Encerrar sessões de atendimento de forma controlada  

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

---

## 🧠 Como o contexto é mantido

O projeto utiliza o padrão mais atual do LangChain para memória conversacional:

- Cada sessão de atendimento possui um `session_id`
- O histórico de mensagens é armazenado em memória
- O modelo recebe o contexto completo da conversa a cada interação
- Isso permite uma **continuidade real de diálogo**, evitando respostas isoladas

Dessa forma, o atendimento se aproxima mais de uma interação humana, e não apenas de respostas pontuais do LLM.

---

## 📁 Estrutura do Projeto

```text
ISPilot/
│
├── main.py
├── prompt_base.txt
├── modelGroq.py
├── modelOpenai.py
├── README.md
├── requirements.txt
