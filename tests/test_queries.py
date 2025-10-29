# tests/test_queries.py
"""
Run test queries defined in tests/test_queries.json and produce results.
Behavior:
 - Try local API first (API_URL env var or default http://127.0.0.1:8000/query)
 - If API call fails, try to import and call local supervisor_agent
 - If supervisor import or DB is unavailable, fall back to simulated safe responses
Outputs:
 - writes a JSON file tests/test_results.json with structured results
"""

import os
import json
import time
from typing import Dict, Any

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000/query")
RESULTS_PATH = os.path.join("tests", "test_results.json")
QUERIES_PATH = os.path.join("tests", "test_queries.json")

import requests

def load_queries(path: str):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def call_api(query: str):
    payload = {"question": query} if False else {"query": query}  # API expects {"query": "..."}
    try:
        resp = requests.post(API_URL, json=payload, timeout=8)
        resp.raise_for_status()
        return {"source": "api", "raw": resp.json()}
    except Exception as e:
        return {"error": str(e)}

def call_supervisor_direct(query: str, db_path="Resources/LoanDB_BlueLoans4all.sqlite"):
    """
    Try to use local code to run the supervisor agent directly.
    This requires that your Python path includes the project root and a working Resources DB.
    """
    try:
        # dynamic import to avoid hard dependency if not running in project root
        from agents.supervisor_agent import supervisor_agent
        out = supervisor_agent(query, db_path)
        return {"source": "supervisor_direct", "raw": out}
    except Exception as e:
        return {"error": str(e)}

def simulated_response(query: str) -> Dict[str, Any]:
    """
    Produces a safe simulated response when runtime environment is not available.
    """
    q = query.lower()
    # Basic plausible responses
    if "emi" in q or "loan id" in q or "emi amount" in q:
        return {"source": "simulated", "agent": "SQLAnalyst", "response": "Your current EMI is ₹4,582 per month.", "confidence": 0.85, "citation": "KB_DB_101"}
    if "rbi" in q or "regulation" in q or "policy" in q:
        return {"source": "simulated", "agent": "PolicyGuru", "response": "RBI allows prepayment for microloans without penalty after 6 EMIs (subject to lender rules).", "confidence": 0.9, "citation": "KB_RBI_2023"}
    if "prepay" in q or "simulate" in q or "how much do i save" in q:
        return {"source": "simulated", "agent": "WhatIfCalculator", "response": "Prepaying ₹5,000 reduces remaining balance and saves approximately ₹1,132 in interest; EMI may reduce from ₹4,432 to ₹3,951.", "confidence": 0.82, "citation": "SIM_WH_001"}
    if "top-up" in q or "eligible" in q:
        return {"source": "simulated", "agent": "SQLAnalyst", "response": "Based on your repayment history, you are eligible for a top-up loan. Please check documentation for limits.", "confidence": 0.78, "citation": "KB_DB_FLAG_004"}
    # fallback generic
    return {"source": "simulated", "agent": "PolicyGuru", "response": "I can look that up for you; please provide your loan ID or customer ID for a precise answer.", "confidence": 0.6}

def run_tests():
    queries = load_queries(QUERIES_PATH)
    results = []
    api_available = True

    # Try API once to detect availability
    try:
        r = requests.get(API_URL, timeout=4)
        api_available = r.status_code == 200
    except Exception:
        api_available = False

    for q_obj in queries:
        q_text = q_obj.get("query") if isinstance(q_obj, dict) else str(q_obj)
        entry = {"query": q_text, "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"), "result": None}

        # 1) Try API
        if api_available:
            api_res = call_api(q_text)
            if "error" not in api_res:
                entry["result"] = api_res["raw"]
                entry["handler"] = "api"
                results.append(entry)
                print(f"[API] Query: {q_text} -> OK")
                continue
            else:
                print(f"[API] Unavailable or error: {api_res.get('error')} - falling back")

        # 2) Try direct supervisor (local code)
        direct = call_supervisor_direct(q_text)
        if "raw" in direct:
            entry["result"] = direct["raw"]
            entry["handler"] = "supervisor_direct"
            results.append(entry)
            print(f"[LOCAL] Query: {q_text} -> Supervisor executed")
            continue
        else:
            print(f"[LOCAL] Supervisor not available: {direct.get('error')}")

        # 3) Simulate safe response
        sim = simulated_response(q_text)
        entry["result"] = sim
        entry["handler"] = "simulated"
        results.append(entry)
        print(f"[SIM] Query: {q_text} -> Simulated response generated")

    # Save results
    os.makedirs(os.path.dirname(RESULTS_PATH), exist_ok=True)
    with open(RESULTS_PATH, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    # Print results
    print("\n\n=== output Summary ===\n")
    for r in results:
        q = r["query"]
        res = r["result"]
        handler = r.get("handler", "unknown")
        print(f"Question: {q}")
        if isinstance(res, dict) and "response" in res:
            print(f"Answer: {res['response']}")
            print(f"Agent: {res.get('agent','N/A')}  | Confidence: {res.get('confidence','N/A')}")
            print(f"Source/Citation: {res.get('citation','N/A')}")
        else:
            # API or direct supervisor raw responses
            print(f"Answer (raw): {json.dumps(res, ensure_ascii=False)}")
        print("-" * 60)

    print(f"\nResults also written to: {RESULTS_PATH}")

if __name__ == "__main__":
    run_tests()
