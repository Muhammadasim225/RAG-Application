# %%
from langchain_community.document_loaders import WebBaseLoader
url=[
    "https://en.wikipedia.org/wiki/Google",
    "https://en.wikipedia.org/wiki/Meta_Platforms",
    "https://en.wikipedia.org/wiki/Microsoft"
]
loader=WebBaseLoader(url)
documents=loader.load()
documents

# %%
import os
from dotenv import load_dotenv
load_dotenv()

# %%
from langchain_text_splitters import RecursiveCharacterTextSplitter
text_splitter=RecursiveCharacterTextSplitter(chunk_size=256,chunk_overlap=62)
texts=text_splitter.split_documents(documents)
texts

# %%
# Vetor Embedding and Vector Store
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.embeddings import HuggingFaceEmbeddings
embeddings=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
from langchain_chroma import Chroma
db=Chroma.from_documents(documents=texts,
          embedding=embeddings,
          persist_directory="chroma_db")



# %%
query="Who is founder of Meta ?"
result=db.similarity_search(query)
print(result[0].page_content)

# %%
from langchain_community.vectorstores import FAISS
db1=FAISS.from_documents(documents=texts,embedding=embeddings)
db1.save_local("faiss_db")

# %%
import os
from langchain_google_genai import ChatGoogleGenerativeAI

os.environ["GOOGLE_API_KEY"] = "AIzaSyBj7kodvpKmhv7Rj_DiXCY2KoilyI30dq4"

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=os.environ["GOOGLE_API_KEY"]
)

print(llm.invoke("Hello, how are you?").content)


# %%
from langchain_core.prompts import ChatPromptTemplate
prompt=ChatPromptTemplate.from_template("""
                                        Answer the question based on the provided context.
                                        Think step by step before giving the final answer.
                                        <context>
                                        {context}
                                        </context>
                                        Question: {input}
""")

# %%
from langchain_classic.chains.combine_documents import create_stuff_documents_chain

document_chain=create_stuff_documents_chain(llm,prompt)

# %%
retriever=db.as_retriever()
retriever

# %%
from langchain_classic.chains import create_retrieval_chain
retrieval_chian=create_retrieval_chain(retriever,document_chain)

response=retrieval_chian.invoke({"input":"Who is the founder of Microsoft?"})

# %%
response["answer"]

# %%


