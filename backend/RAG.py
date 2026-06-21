from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()

# ✅ Initialize LLM (uses API key from environment)
llm = ChatOpenAI(temperature=0)


def create_retriever():
    docs = []

    files = [
        "banking_fraud_patterns.txt",
        "fraud_patterns.txt",
        "FORM-IF-1.txt",
        "IT-Act-Rules_2000_0.txt"
    ]

    for file in files:
        loader = TextLoader(file)
        docs.extend(loader.load())

    # ✅ embeddings
    embeddings = OpenAIEmbeddings()

    vectorstore = FAISS.from_documents(
        docs,
        embeddings
    )

    return vectorstore.as_retriever()


def build_case_with_rag(anomalies, retriever):

    if len(anomalies) == 0:
        return "No suspicious activity detected."

    sample_data = anomalies.head(10).to_string()

    docs = retriever.invoke(sample_data)   # ✅ updated method

    context = "\n".join([doc.page_content for doc in docs])

    response = llm.invoke(f"""
    You are a cybercrime analyst.

    Context:
    {context}

    Data:
    {sample_data}

    Task:
    - Identify type of fraud
    - Explain pattern
    - Mention relevant Indian cyber laws

    Give a detailed investigation report.
    """)

    return response.content


def generate_fir_rag(case_text, retriever):

    docs = retriever.invoke("FIR format India cyber crime")

    context = "\n".join([d.page_content for d in docs])

    fir = llm.invoke(f"""
    Generate a formal FIR using Indian format.

    Format reference:
    {context}

    Case details:
    {case_text}

    Make it realistic, structured, and formal.
    """)

    return fir.content