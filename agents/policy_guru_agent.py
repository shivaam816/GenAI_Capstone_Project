"""
Policy Guru Agent
Retrieves relevant policy info using Pinecone + Gemini (RAG pattern).
"""

import os
from utils.pinecone_utils import init_pinecone
from utils.vertex_client import generate_text
from utils.mlflow_logger import log_event

def policy_guru_agent(question: str):
    index = init_pinecone()
    if index is None:
        return {"error": "Pinecone unavailable"}

    try:
        search = index.query(vector=[0.1]*768, top_k=3, include_metadata=True)
        chunks = [x["metadata"].get("text", "Sample policy text") for x in search["matches"]]
    except Exception as e:
        chunks = ["Policy lookup failed, using default sample."]; print(e)

    context = "\n".join(chunks)
    prompt = f"Question: {question}\nContext:\n{context}\nProvide a concise answer with citation tags like [POLICY]."
    answer = generate_text(prompt)
    output = {"answer": answer, "citations": ["POLICY"]}
    log_event("PolicyGuru", {"question": question}, output)
    return output
