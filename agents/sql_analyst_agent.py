"""
SQL Analyst Agent
Converts natural-language loan queries into SQL, runs against the local/GCS SQLite DB.
"""

import os, sqlite3, pandas as pd
from utils.vertex_client import generate_text
from utils.mlflow_logger import log_event

def run_sql_query(db_path, query):
    conn = sqlite3.connect(db_path)
    try:
        df = pd.read_sql_query(query, conn)
        return df
    except Exception as e:
        return pd.DataFrame({"error": [str(e)]})
    finally:
        conn.close()

def sql_analyst_agent(question: str, db_path: str):
    prompt = f"""
    You are a data analyst. Translate the following user question into a safe SQL query.
    Ensure it only queries allowed tables like 'loans'.
    Question: {question}
    """
    sql_query = generate_text(prompt)
    print(f"[DEBUG] Generated SQL: {sql_query}")

    result = run_sql_query(db_path, sql_query)
    output = result.to_dict(orient="records")
    log_event("SQLAnalyst", {"question": question, "query": sql_query}, output)
    return output
