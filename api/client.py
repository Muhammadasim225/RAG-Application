import requests
import streamlit as st

def get_ollama_response(text_input):
    res=requests.post("http://localhost:5000/story/invoke",json={"input":{'topic':text_input}})

    return res.json()['output']

st.title("Langchain Demo with Ollama LLM")
input_text1=st.text_input("Write a poem on")

if input_text1:
    st.write(get_ollama_response(input_text1))