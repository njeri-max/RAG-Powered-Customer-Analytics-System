from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from app.embeddings import embed_texts
from app.vectorstore import get_vector_store
from app.rag import answer_question
from app.monitoring import log_query_run
from app.config import settings
import uuid

app = FastAPI(title="RAG Customer Analytics")

class DocIn(BaseModel):
    id: str | None = None
    text: str
    metadata: dict | None = None

class QueryIn(BaseModel):
    question: str
    top_k: int | None = None


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/ingest")
async def ingest(docs: List[DocIn]):
    store = get_vector_store()
    texts = [d.text for d in docs]
    ids = [d.id or str(uuid.uuid4()) for d in docs]
    metadatas = []
    for d in docs:
        md = d.metadata or {}
        md['text'] = d.text
        metadatas.append(md)
    vectors = embed_texts(texts)
    store.upsert(ids, vectors, metadatas)
    return {"ingested": len(ids)}


@app.post("/query")
async def query(q: QueryIn):
    result = answer_question(q.question, top_k=q.top_k)
    try:
        log_query_run(q.question, q.top_k or settings.rag_top_k, result['latency'], result['answer'], extra={'sources': len(result['sources'])})
    except Exception:
        pass
    return result


@app.get("/stats")
async def stats():
    # Minimal stats endpoint
    return {"pinecone_configured": bool(settings.pinecone_api_key)}


@app.get("/dump")
async def dump_store():
    """Demo-only: return stored document ids and metadatas for the fallback store.
    If Pinecone is configured, return a short note instead of attempting to dump the index.
    """
    store = get_vector_store()
    if getattr(store, "use_pinecone", False):
        return {"pinecone": True, "note": "Pinecone is configured. Use the Pinecone console or client to inspect vectors."}
    # fallback: return list of stored ids and metadatas
    items = []
    try:
        for _id, md in zip(store.ids, store.metadatas):
            items.append({"id": _id, "metadata": md})
    except Exception:
        return {"error": "No dump available"}
    return {"items": items}
