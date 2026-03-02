import requests
import os

API = os.environ.get('RAG_API','http://localhost:8000')

SAMPLE = [
    {"text": "Customer A churn rate increased by 5% after pricing change in Q4.", "metadata": {"source":"report_q4","customer":"A"}},
    {"text": "Customer B increased purchases after targeted email campaign.", "metadata": {"source":"email_campaign","customer":"B"}},
    {"text": "Overall NPS improved by 2 points when new support process was introduced.", "metadata": {"source":"support_review"}}
]

r = requests.post(f"{API}/ingest", json=SAMPLE)
print(r.status_code, r.text)
