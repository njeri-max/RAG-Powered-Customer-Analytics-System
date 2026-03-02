#!/usr/bin/env python3
"""Demo runner: ingest sample docs, run a query, save outputs to `outputs/`.

Usage: python scripts/demo_run.py
"""
import os
import time
import json
from pathlib import Path
import requests

API = os.environ.get('RAG_API', 'http://127.0.0.1:8000')
OUT = Path('outputs')
OUT.mkdir(exist_ok=True)

SAMPLE = [
    {"text": "Customer A churn rate increased by 5% after pricing change in Q4.", "metadata": {"source":"report_q4","customer":"A"}},
    {"text": "Customer B increased purchases after targeted email campaign.", "metadata": {"source":"email_campaign","customer":"B"}},
    {"text": "Overall NPS improved by 2 points when new support process was introduced.", "metadata": {"source":"support_review"}}
]

def ingest():
    r = requests.post(f"{API}/ingest", json=SAMPLE, timeout=30)
    open(OUT / 'ingest_out.json', 'w', encoding='utf-8').write(json.dumps(r.json(), indent=2))
    print('Ingest status:', r.status_code)

def query():
    q = {"question": "Which customers showed increased purchases and why?", "top_k": 3}
    r = requests.post(f"{API}/query", json=q, timeout=600)
    open(OUT / 'query_out.json', 'w', encoding='utf-8').write(json.dumps(r.json(), indent=2))
    print('Query status:', r.status_code)

def main():
    print('Health:', requests.get(f"{API}/health").text)
    ingest()
    # small delay to allow any async processing
    time.sleep(1)
    query()
    print('\nSaved outputs to outputs/')
    print('Health URL:', f"{API}/health")
    print('Stats URL:', f"{API}/stats")
    print('Dump URL (demo):', f"{API}/dump")
    print('Open MLflow UI (if configured): http://127.0.0.1:5000')

if __name__ == '__main__':
    main()
