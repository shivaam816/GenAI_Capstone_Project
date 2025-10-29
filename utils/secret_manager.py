"""
Google Secret Manager utility.
Falls back to .env or mock placeholders if GCP access not available.
"""

import os, json
from google.cloud import secretmanager

def get_secret(secret_id):
    # Check .env or local environment first
    if secret_id in os.environ:
        return os.environ[secret_id]

    try:
        client = secretmanager.SecretManagerServiceClient()
        name = f"projects/{os.getenv('GCP_PROJECT_ID', 'mock_project')}/secrets/{secret_id}/versions/latest"
        resp = client.access_secret_version(request={"name": name})
        payload = resp.payload.data.decode("UTF-8")
        return payload
    except Exception as e:
        print(f"[WARN] Could not retrieve secret {secret_id}: {e}")
        return f"mock_{secret_id}"
