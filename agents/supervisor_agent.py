"""
Supervisor Agent
Orchestrates all agents using LangGraph-like logic.
Classifies intent and routes to correct agent.
"""

from agents.sql_analyst_agent import sql_analyst_agent
from agents.policy_guru_agent import policy_guru_agent
from agents.whatif_calculator_agent import whatif_calculator_agent
from utils.mlflow_logger import log_event

def classify_intent(question: str):
    q = question.lower()
    if "emi" in q or "interest" in q or "top-up" in q:
        return "sql"
    elif "policy" in q or "rbi" in q or "regulation" in q:
        return "policy"
    elif "prepayment" in q or "simulate" in q or "calculate" in q:
        return "calc"
    else:
        return "unknown"

def supervisor_agent(question: str, db_path: str):
    intent = classify_intent(question)
    print(f"[INFO] Detected intent: {intent}")

    if intent == "sql":
        resp = sql_analyst_agent(question, db_path)
    elif intent == "policy":
        resp = policy_guru_agent(question)
    elif intent == "calc":
        resp = whatif_calculator_agent(50000, 12.0, 12, prepayment=5000)
    else:
        resp = {"message": "Sorry, I didn't understand your request."}

    log_event("Supervisor", {"question": question, "intent": intent}, resp)
    return resp
