Demo notes — RAG Customer Analytics MVP

Goal
- Quickly show stakeholders how the RAG system ingests documents, retrieves relevant context, and generates concise answers.

Demo checklist (5 minutes)
1. Start the API server (show terminal logs):
   - `venvE\Scripts\python.exe -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000`
   - Open browser to `http://127.0.0.1:8000/health` to show `{"status":"ok"}`.

2. Run the demo runner (ingest + query):
   - `python scripts/demo_run.py`
   - Show `outputs/query_out.json` (open in editor or `type outputs\query_out.json`).

3. Inspect stored docs:
   - `GET http://127.0.0.1:8000/dump` (demo-only endpoint) — shows stored ids and metadatas.

4. Show MLflow (if configured):
   - `mlflow ui --port 5000` and open `http://127.0.0.1:5000` to show runs and the saved `answer.txt`.

5. (Optional remote demo) Expose via ngrok:
   - Ensure `ngrok` is installed, then run `ngrok http 8000` or use `scripts/ngrok_demo.ps1`.
   - Share generated HTTPS URL for remote stakeholders.

Talking points for stakeholders
- This demo is an MVP showing core RAG flow: ingest → embed → retrieve → generate.
- We use a hybrid vector store design: Pinecone when configured; an in-memory fallback for demos.
- MLflow records basic metrics to allow future monitoring and model comparisons.
- Next steps to productionize: persistent vectorstore, auth, dedicated LLM service, monitoring dashboards, CI.

Troubleshooting
- If the generation is slow, it is likely downloading models; wait a few minutes on first run.
- If `docker` or `ngrok` missing, run locally via `uvicorn` and use Postman or the provided `postman_collection.json`.

Artifacts
- `outputs/query_out.json` — saved query result.  
- `postman_collection.json` — import into Postman for fast API calls.

Contact
- For changes or production hardening, assign tasks: deduplication, persistent index, LLM backend swap, auth, tests.
