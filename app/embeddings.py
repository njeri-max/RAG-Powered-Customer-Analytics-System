from app.config import settings
import numpy as np

_model = None

def get_embedding_model():
    global _model
    if _model is None:
        # lazy import to avoid heavy dependencies at module import time
        from sentence_transformers import SentenceTransformer
        _model = SentenceTransformer(settings.embedding_model)
    return _model


def embed_texts(texts: list[str]) -> np.ndarray:
    model = get_embedding_model()
    emb = model.encode(texts, show_progress_bar=False, convert_to_numpy=True)
    return emb


def embed_text(text: str) -> np.ndarray:
    return embed_texts([text])[0]
