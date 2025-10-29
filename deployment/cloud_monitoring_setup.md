# Cloud Monitoring Setup Notes

1. Enable Cloud Logging and Cloud Monitoring APIs in GCP.
2. Add environment variables:
   - GOOGLE_CLOUD_PROJECT
   - LOGGING_ENABLED=true
3. Deploy the service via Cloud Run:
   gcloud run deploy loan-navigator --image gcr.io/$PROJECT_ID/loan-navigator:latest
4. Logs can be viewed in GCP Console → Operations → Logs Explorer.
5. For tracing LLM calls, integrate MLflow logs with Cloud Storage backend.
