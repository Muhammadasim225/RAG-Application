from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StructuredOutputParser
import streamlit as st
from dotenv import load_dotenv
import os
load_dotenv()
os.environ['OPENAI_API_KEY']=os.getenv("OPENAI_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"]="true"
os.environ["LANGCHAIN_API_KEY"]=os.getenv("LANGCHAIN_API_KEY")


prompt_template=ChatPromptTemplate.from_messages([
    ("system","You are a helpful assistant that helps people find information."),
    ("user","Question:{question}")
])

st.title("AI Chatbot")
input_text=st.text_input("Search for anything")