from fastapi import FastAPI
from pydantic import BaseModel
from rag_pipeline import ask_query
from fastapi.middleware.cors import CORSMiddleware
app=FastAPI()

app.add_middleware(
    CORSMiddleware,                # ← middleware class, **required**
    allow_origins=["http://localhost:3000"],  # frontend origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QueryRequest(BaseModel):
    query:str

@app.post("/ask")
def ask(request:QueryRequest):
    response=ask_query(request.query)
    return {"answer":response}

