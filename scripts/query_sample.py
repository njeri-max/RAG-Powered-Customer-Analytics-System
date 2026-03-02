import requests
import os

API = os.environ.get('RAG_API','http://localhost:8000')

q = {"question": "Which customers showed increased purchases and why?", "top_k": 3}

r = requests.post(f"{API}/query", json=q)
print(r.status_code)
print(r.json())
