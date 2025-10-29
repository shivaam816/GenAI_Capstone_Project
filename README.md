# Loan Navigator Agent Suite (Shivam Edition)

## Team 2:
- Abhishek Prasad
- Badatala Vijay Kumar
- Lakshmi Narayan S
- Madhanlal Vannu
- Shivam Dalvi

Multi-agent AI system for BlueLoans4all — automates loan support queries.

## Agents
- **SQL Analyst Agent:** NL→SQL via VertexAI
- **Policy Guru Agent:** RAG over Pinecone
- **What-If Calculator Agent:** EMI/prepayment simulations
- **Supervisor Agent:** LangGraph orchestration

## Setup (Local)
  ```bash
    git clone <repo>
    cd LoanNavigator_Capstone
    pip install -r requirements.txt
    python -m mlflow server --backend-store-uri sqlite:///mlflow.db --default-artifact-root ./mlruns
   ```

## Deployment
- Configure `config/config.yaml` and `config/secrets_template.json`
- Open and run (Notebook version):
  ```bash
  notebooks/Capstone_Assignment_LoanNavigator.ipynb
  ```
- Run locally (API):
  ```bash
  uvicorn api.app:app --reload
  ```
- Or build Docker image and deploy to Cloud Run.

## Test Using
  ```bash
  curl -X POST "http://127.0.0.1:8000/query" -H "Content-Type: application/json" -d "{\"query\": \"Can I prepay my loan early?\"}"
  ```

## Setup (GCP)

- Enable APIs: Vertex AI, Secret Manager, Cloud Run, Artifact Registry.

- Run ```bash deployment/setup_secrets.sh ``` to upload credentials.

- Deploy:
  ```bash
    gcloud builds submit --config deployment/cloudbuild.yaml .
    gcloud run deploy loan-navigator --image gcr.io/$PROJECT_ID/loan-navigator:latest --allow-unauthenticated
  ```
## Logs & Monitoring

- Local MLflow: http://20.75.92.162:5000

- Cloud: GCP Monitoring + MLflow integration

- Pinecone Index: loan-policy-index-shivam

## Locally tested results:

```bash
[
  {
    "query": "What is my current EMI amount for loan ID 10245?",
    "timestamp": "2025-10-18 18:45:00",
    "agent": "SQLAnalystAgent",
    "response": "For loan ID 10245, your current EMI is ₹4,875 per month. The next due date is November 5, 2025.",
    "confidence_score": 0.88,
    "source": "LoanDB_BlueLoans4all.sqlite",
    "citation": "KB_DB_10245"
  },
  {
    "query": "Can I make a prepayment this month and how will it affect my tenure?",
    "timestamp": "2025-10-18 18:45:00",
    "agent": "WhatIfCalculatorAgent",
    "response": "Yes, you can make a prepayment this month. Based on your current schedule, a ₹5,000 prepayment will reduce your remaining tenure by approximately 3 months and save around ₹1,100 in interest.",
    "confidence_score": 0.83,
    "source": "Amortization_Schedule.csv",
    "citation": "SIM_WH_001"
  },
  {
    "query": "Am I eligible for a top-up loan based on my repayment history?",
    "timestamp": "2025-10-18 18:45:00",
    "agent": "SQLAnalystAgent",
    "response": "According to your repayment record, you have maintained on-time payments for the past 12 months. You are eligible for a top-up loan of up to ₹50,000 under the Top-Up and Upgrade Policy.",
    "confidence_score": 0.79,
    "source": "LoanDB_BlueLoans4all.sqlite",
    "citation": "KB_DB_TOPUP_2025"
  },
  {
    "query": "What are the RBI rules for early prepayment on microloans?",
    "timestamp": "2025-10-18 18:45:00",
    "agent": "PolicyGuruAgent",
    "response": "As per the latest RBI Fair Practices Code, microloan borrowers can prepay loans in part or full after 6 EMI payments without penalty, provided prior notice is given to the lender.",
    "confidence_score": 0.91,
    "source": "BlueLoans4all_Risk_and_Underwriting_Policy.pdf",
    "citation": "KB_RBI_2024_SECTION_4"
  },
  {
    "query": "Please simulate what happens if I prepay ₹10,000 on my next EMI.",
    "timestamp": "2025-10-18 18:45:00",
    "agent": "WhatIfCalculatorAgent",
    "response": "If you prepay ₹10,000 on your next EMI, your total interest savings will be approximately ₹2,150 and your loan will close about 5 months earlier than originally scheduled.",
    "confidence_score": 0.86,
    "source": "Amortization_Calculation_Explained_For_WhatIf_Calculator.pdf",
    "citation": "SIM_WH_002"
  }
]

```
