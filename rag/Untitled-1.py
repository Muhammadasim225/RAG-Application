import streamlit as st
from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_classic.chains import create_retrieval_chain
import os

# ---------------------------
# 1. Load Documents
# ---------------------------
@st.cache_resource
def load_db():
    urls = [
        "https://en.wikipedia.org/wiki/Google",
        "https://en.wikipedia.org/wiki/Meta_Platforms",
        "https://en.wikipedia.org/wiki/Microsoft"
    ]
    loader = WebBaseLoader(urls)
    docs = loader.load()

    # Split
    splitter = RecursiveCharacterTextSplitter(chunk_size=256, chunk_overlap=62)
    texts = splitter.split_documents(docs)

    # Embedding
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

    # Vector DB
    db = Chroma.from_documents(texts, embeddings, persist_directory="chroma_db")

    return db

db = load_db()

# ---------------------------
# 2. LLM Model
# ---------------------------
os.environ["GOOGLE_API_KEY"] = "YOUR_GOOGLE_API_KEY"

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=os.environ["GOOGLE_API_KEY"]
)

# Prompt
prompt = ChatPromptTemplate.from_template("""
Answer the question based on the provided context.
Think step by step before giving the final answer.

<context>
{context}
</context>

Question: {input}
""")

document_chain = create_stuff_documents_chain(llm, prompt)
retriever = db.as_retriever()
rag_chain = create_retrieval_chain(retriever, document_chain)

# ---------------------------
# 3. Streamlit UI
# ---------------------------
st.title("🔍 RAG App with Gemini + LangChain + Chroma")

query = st.text_input("Ask your question based on context:")

if query:
    response = rag_chain.invoke({"input": query})
    st.write("### ✅ Answer:")
    st.write(response["answer"])
