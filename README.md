# 🚀 GenAI-RAG-Agent

An end-to-end **Generative AI project** combining:

* LLM (OpenAI)
* RAG (Retrieval Augmented Generation)
* Vector Database (FAISS)
* Transformer Embeddings
* AI Agent
* MCP-style Tool Integration

---

## 📌 Project Overview

This project allows you to **ask questions from your own data** (text files) like ChatGPT.

Instead of relying only on the model’s knowledge, it:

1. Converts documents into embeddings (Transformer)
2. Stores them in a Vector DB (FAISS)
3. Retrieves relevant data (RAG)
4. Uses LLM to generate accurate answers
5. AI Agent decides when to use retrieval

---

## 🧠 Architecture

```
User Query
   ↓
AI Agent
   ↓
Tool (RAG)
   ↓
Vector DB (FAISS)
   ↓
Relevant Context
   ↓
LLM (OpenAI)
   ↓
Final Answer
```

---

## 🔥 Features

* 📄 Query your own documents
* 🧠 Reduced hallucination using RAG
* 🤖 Intelligent agent-based decision making
* ⚡ Fast retrieval using FAISS
* 🔌 Modular MCP-style tool design

---

## 📁 Project Structure

```
GenAI-RAG-Agent/
│── app.py
│── requirements.txt
│── .env
│── README.md
│── data/
│    └── sample.txt
```

---

## ⚙️ Installation

```bash
git clone https://github.com/your-username/GenAI-RAG-Agent.git
cd GenAI-RAG-Agent
pip install -r requirements.txt
```

---

## 🔑 Environment Setup

Create a `.env` file in the root folder:

```
OPENAI_API_KEY=your_api_key_here
```

---

## ▶️ Run the Project

```bash
python app.py
```

---

## 💬 Example Usage

```
Ask: What is AI?
Answer: Artificial Intelligence (AI) is transforming industries.

Ask: What is RAG?
Answer: RAG combines retrieval and generation.
```

---

## 🧩 Tech Stack

| Component  | Technology               |
| ---------- | ------------------------ |
| LLM        | OpenAI (gpt-4o-mini)     |
| Embeddings | Sentence Transformers    |
| Vector DB  | FAISS                    |
| Framework  | LangChain                |
| Agent      | LangChain Agent          |
| Protocol   | MCP-style tool interface |

---

## 🎯 Real Use Case

* Company internal chatbot
* Document Q&A system
* Knowledge base assistant
* Customer support automation

---

## 🚀 Future Improvements

* 📄 PDF / DOCX support
* 🌐 Web scraping + RAG
* 🎨 Streamlit UI
* 🤖 Multi-agent system (LangGraph / CrewAI)
* ☁️ Cloud deployment (AWS / Azure)

---

## 🧠 Interview Summary (Use This)

> “This project integrates LLM, RAG, vector database, and AI agents. Documents are converted into embeddings using transformers and stored in FAISS. When a query is asked, relevant context is retrieved and passed to the LLM. An AI agent decides when to use retrieval tools. This reduces hallucination and enables accurate, domain-specific answers.”

---

## 👨‍💻 Author

Your Name

---

## ⭐ If you like this project

Give it a star ⭐ on GitHub and share it!
