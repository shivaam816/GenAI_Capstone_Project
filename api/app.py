"""
FastAPI wrapper around Supervisor Agent.
Run locally:  uvicorn api.app:app --reload
Deploy on Cloud Run using Dockerfile.
"""

from fastapi import FastAPI
from pydantic import BaseModel
from agents.supervisor_agent import supervisor_agent

app = FastAPI(title="LoanNavigator API", version="1.0")

class QueryRequest(BaseModel):
    question: str

@app.get("/")
def root():
    return {"message": "LoanNavigator API is up and running."}

@app.post("/query")
def query_loan_agent(req: QueryRequest):
    db_path = "Resources/LoanDB_BlueLoans4all.sqlite"
    result = supervisor_agent(req.question, db_path)
    return {"question": req.question, "response": result}
