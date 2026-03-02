# RAG-Powered Customer Analytics — MVP

This is a small, demo-ready Retrieval‑Augmented Generation (RAG) service built to show how you can combine embeddings, a vector index, and a text generator to answer analytics questions from your documents.

Why this exists
- Quickly demonstrate an end-to-end RAG flow: ingest documents → index embeddings → retrieve relevant context → generate an answer.
- Designed as an MVP for stakeholders to try and understand the architecture and next steps to productionize.

What’s included
- A FastAPI service (`app/`) with endpoints to ingest documents and run queries.
- Embeddings via `sentence-transformers` and a vector storage layer that uses Pinecone when available or a small in-memory fallback.
- A simple text generator using `transformers` (easy to swap to a hosted LLM).
- Basic MLflow hooks for logging queries and latency (optional).
- Demo helpers: `scripts/demo_run.py`, `postman_collection.json`, and `DEMO_NOTES.md`.

Quick demo (5–10 minutes)
1. Prepare environment

```powershell
# create venv (if you haven't already)
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Start the API (keep this terminal open to show logs)

```powershell
venvE\Scripts\python.exe -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

3. Run the demo script (in another terminal)

```powershell
python scripts/demo_run.py
```

This will: check health, ingest three sample documents, run a query, and save the output to `outputs/query_out.json`.

4. Inspect results

```powershell
type outputs\query_out.json
curl http://127.0.0.1:8000/dump
```

5. (Optional) Show MLflow UI

```powershell
mlflow ui --port 5000
# open http://127.0.0.1:5000
```

Sharing the demo remotely
- Use `ngrok http 8000` to create a temporary public URL (see `scripts/ngrok_demo.ps1`).
- Only do this for short demos; never expose secrets.

Preparing for GitHub
- Don’t commit your virtual environment or local artifacts. A `.gitignore` has been added to exclude `venvE/`, `.venv/`, `outputs/`, `mlruns/`, and other temp files.
- Before pushing, remove any large local files (e.g., the `venvE/` folder) and ensure `.env` is not committed.

Simple push steps

```powershell
git init
git add .
git commit -m "Add RAG Customer Analytics MVP"
# create a repo on GitHub and then:
git remote add origin https://github.com/your-org/your-repo.git
git branch -M main
git push -u origin main
```

If Git blocks large files, remove them first (for example `venvE/`).

What to show stakeholders
- The terminal running `uvicorn` so they can see requests and logs.
- The `outputs/query_out.json` showing answer + sources + latency.
- The `/dump` endpoint to confirm ingested documents.
- MLflow UI (if configured) to show tracking of query runs.

Next steps to production (recommended)
- Persist the vector index (use Pinecone or a persisted local index).
- Replace the local generator with a hosted LLM for better quality and reliability.
- Add authentication and rate limiting for safety.
- Add ingestion deduplication and data validation.
- Add tests and CI pipeline.

If you want, I can: add a short script to create a GitHub repo and push automatically, remove local venv files here, or implement deduplication. Tell me which and I’ll proceed.

Demo Screenshots (what to include)
---------------------------------
Add a few screenshots to the repo so visitors immediately see the MVP in action. Create an `images/` folder and save images with these exact names so the README can display them:

- `images/terminal.svg` — terminal showing `uvicorn` logs and a recent `/query` request.
- `images/query.svg` — open `outputs/query_out.json` in an editor, showing `answer`, `sources`, and `latency`.
- `images/dump.svg` — browser or curl output showing `GET /dump` results.
- `images/mlflow.svg` — MLflow UI run listing (if you used MLflow).
- `images/ngrok.svg` — the ngrok public URL dashboard (if used).

How to take screenshots on Windows
- Use Snipping Tool: open Start → Snipping Tool → New → select area → Save. Save into the `images/` folder with the names above.
- Or press `PrtScn` then paste into Paint and save.
- For short animated demos, use LICEcap or Loom to create a GIF/MP4 and place it in `images/` (large files may be blocked by GitHub — prefer still images).

How to embed screenshots in this README
Add the files to `images/`, commit them, then embed like this (already added below):

```md
![Terminal logs](images/terminal.svg)
![Query result](images/query.svg)
![Dump endpoint](images/dump.svg)
![MLflow UI](images/mlflow.svg)
```

When you commit the images and push, GitHub will render them in the README so stakeholders see concrete evidence the demo ran.

Want me to add placeholder images now (so the README shows layout) or should I wait for your real screenshots? If you want placeholders, I'll add small sample PNGs into `images/`.
