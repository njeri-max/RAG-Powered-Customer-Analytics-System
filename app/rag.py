from app.embeddings import embed_text, embed_texts
from app.vectorstore import get_vector_store
from app.generator import generate
from app.config import settings
import time
import numpy as np
from typing import List, Dict


def build_prompt(contexts: List[str], question: str) -> str:
    prompt = """You are a helpful analytics assistant. Use the provided customer analytics context to answer the question concisely. If insufficient info, say you don't know."""
    prompt += "\n\nContext:\n"
    for i, c in enumerate(contexts):
        prompt += f"[{i+1}] {c}\n"
    prompt += f"\nQuestion: {question}\nAnswer:"
    return prompt


def answer_question(question: str, top_k: int = None) -> Dict:
    start = time.time()
    if top_k is None:
        top_k = settings.rag_top_k
    store = get_vector_store()
    q_emb = embed_text(question)
    results = store.query(q_emb, top_k=top_k)
    contexts = []
    for r in results:
        meta = r.get('metadata', {})
        contexts.append(meta.get('text', ''))
    prompt = build_prompt(contexts, question)
    generated = generate(prompt)
    duration = time.time() - start
    return {
        'answer': generated,
        'sources': results,
        'latency': duration,
    }
