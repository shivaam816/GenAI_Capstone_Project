"""
Centralized MLflow logger; works both locally and on GCP.
"""

import mlflow, os, datetime

def init_mlflow():
    local_uri = "http://20.75.92.162:5000/"
    tracking_uri = os.getenv("MLFLOW_TRACKING_URI", local_uri)
    mlflow.set_tracking_uri(tracking_uri)
    mlflow.set_experiment("LoanNavigator_Capstone")
    print(f"[INFO] MLflow tracking set to {tracking_uri}")
    return tracking_uri

def log_event(agent_name, inputs, outputs, status="success"):
    """Log key information for debugging / traceability."""
    with mlflow.start_run(run_name=f"{agent_name}_{datetime.datetime.now().isoformat()}"):
        mlflow.log_params({"agent": agent_name, "status": status})
        mlflow.log_dict(inputs, "inputs.json")
        mlflow.log_dict(outputs, "outputs.json")
