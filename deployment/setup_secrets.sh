#!/bin/bash
# Uploads local secrets to Google Secret Manager
gcloud secrets create pinecone_api_key --replication-policy="automatic" || true
gcloud secrets versions add pinecone_api_key --data-file=<(echo $PINECONE_API_KEY)
gcloud secrets create mlflow_tracking_uri --replication-policy="automatic" || true
gcloud secrets versions add mlflow_tracking_uri --data-file=<(echo $MLFLOW_TRACKING_URI)
echo "Secrets pushed to GCP Secret Manager."
