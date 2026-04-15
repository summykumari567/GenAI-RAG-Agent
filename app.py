import os
from dotenv import load_dotenv

from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA
from langchain.chat_models import ChatOpenAI
from langchain.agents import initialize_agent, Tool

# Load API key
load_dotenv()

# Load data
with open("data/sample.txt") as f:
    texts = [f.read()]

# Embeddings (Transformer)
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# Vector DB
db = FAISS.from_texts(texts, embeddings)

# RAG
retriever = db.as_retriever()
llm = ChatOpenAI(model="gpt-4o-mini")

rag_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever
)

# MCP-style tool
def rag_tool(query):
    return rag_chain.run(query)

tools = [
    Tool(
        name="Document Search",
        func=rag_tool,
        description="Answer questions from documents"
    )
]

# Agent
agent = initialize_agent(
    tools,
    llm,
    agent="zero-shot-react-description",
    verbose=True
)

# Run
print("🤖 GenAI RAG Agent running...")

while True:
    query = input("\nAsk: ")
    if query.lower() == "exit":
        break

    response = agent.run(query)
    print("Answer:", response)