from langchain_community.document_loaders import WebBaseLoader
import os
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain_classic.chains import create_retrieval_chain
load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")


url=[
    "https://en.wikipedia.org/wiki/Google",
    "https://en.wikipedia.org/wiki/Meta_Platforms",
    "https://en.wikipedia.org/wiki/Microsoft"
]

def load_documents(abc):
    print("-----------------Loading Documents--------------------")
    docs=[]
    for u in abc:
        loader=WebBaseLoader(u)
        docs.extend(loader.load())
    print("-----------------Document Loaded Successfully--------------------")
    return docs


aa=load_documents(url)
print(aa)

def perform_chunking(vct):
    print("-----------------Performing Chunkig-----------------")
    text_splitter=RecursiveCharacterTextSplitter(chunk_size=256,chunk_overlap=62)
    texts=text_splitter.split_documents(vct)
    print("-----------------Chunking Performed Successfully-----------------")
    return texts

bb=perform_chunking(aa)
bb

def create_vector_store(ret):
    print("------------------Creating Vector Store-----------------")
    embeddings=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    db=Chroma.from_documents(documents=ret,embedding=embeddings,persist_directory="chroma_db")
    print("-----------------Vector Store created Successfully----------------")
    return db


cc=create_vector_store(bb)
cc

def similarity_search(abc,query):
    print("------------------Performing Similarity Search-----------------")
    result=abc.similarity_search(query)
    print("-----------------Similarity Search Performed Successfully----------------")
    return result

dd=similarity_search(cc,"How many office of Microsoft in the world?")

print(dd[0].page_content)

def define_llm():
    print("------------------Defining LLM-----------------")
    llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash",api_key=os.environ["GOOGLE_API_KEY"])
    print("-----------------LLM Defined Successfully----------------")
    return llm

ee=define_llm()
ee

document=ChatPromptTemplate.from_template("""You are a helpful assistant, Please answer question based on the provided context. Think step by step before giving the final answer.
<context>
{context}
</context>
Question: {input}""")

dwq=create_stuff_documents_chain(ee,document)


retriever=cc.as_retriever()

retrieval_chain=create_retrieval_chain(retriever,dwq)

def ask_query(query):
    print("------------------Asking Query-----------------")
    res=retrieval_chain.invoke({"input":query})
    return res["answer"]


print( ask_query("How many offices does Microsoft have in the world?") )



