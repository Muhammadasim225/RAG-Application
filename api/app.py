from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langserve import add_routes
import uvicorn
import os
from langchain_ollama import OllamaLLM
from dotenv import load_dotenv
load_dotenv()

app=FastAPI(
    title="Langchain Server",
    version="1.0",
    description="A simple API server"
)

llm=OllamaLLM(model="tinyllama")
prompt=ChatPromptTemplate.from_template("Write an engaging story about {topic}.")

add_routes(
    app,
    prompt|llm,
    path="/story"
)

if __name__=="__main__":
    uvicorn.run(app,host="localhost",port=5000)
