"""
Pinecone helper functions.
Creates or incase not created before creates and connects to 'loan-policy-index-shivam'.
"""

import os
from pinecone import Pinecone, ServerlessSpec

def init_pinecone(index_name="loan-policy-index-shivam", dimension=768):
    api_key = os.getenv("PINECONE_API_KEY", "mock_pinecone_key")
    env = os.getenv("PINECONE_ENVIRONMENT", "gcp-starter")

    print(f"[INFO] Connecting to Pinecone using key: {api_key[:6]}... (mock ok)")
    pc = Pinecone(api_key=api_key)

    try:
        existing = [i["name"] for i in pc.list_indexes()]
        if index_name not in existing:
            print(f"[INFO] Creating new Pinecone index: {index_name}")
            pc.create_index(
                name=index_name,
                dimension=dimension,
                metric="cosine",
                spec=ServerlessSpec(cloud="aws", region="us-east-1"),
            )
        else:
            print(f"[INFO] Pinecone index '{index_name}' already exists.")
        return pc.Index(index_name)
    except Exception as e:
        print(f"[ERROR] Pinecone init failed: {e}")
        return None
