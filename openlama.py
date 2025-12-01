from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_community.llms import Ollama
from langchain_core.runnables import RunnableSequence
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

st.title("OpenLLaMA with LangChain and Streamlit")
st.write("This app demonstrates how to use OpenLLaMA models with Langchain and Streamlit.")
st.write("You can use either Ollama or OpenAI as the backend LLM provider.")

# Prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant that helps people find information."),
    ("user", "Question: {question}")
])

# LLM
llm = Ollama(model="tinyllama")

# Output parser
chain = RunnableSequence(prompt | llm)


# Input
question = st.text_input("Ask a question:")


if question:
    response = chain.invoke({"question": question})
    st.write(response)