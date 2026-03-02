import os
import numpy as np
from typing import List, Dict, Any
from app.config import settings

# Try to import Pinecone if available
try:
    import pinecone
    _HAS_PINECONE = True
except Exception:
    _HAS_PINECONE = False

# Simple in-memory fallback using brute-force / sklearn
try:
    from sklearn.neighbors import NearestNeighbors
    _HAS_SKLEARN = True
except Exception:
    _HAS_SKLEARN = False


class VectorStore:
    def __init__(self):
        self.use_pinecone = False
        self.index_name = settings.pinecone_index
        if settings.pinecone_api_key and _HAS_PINECONE:
            pinecone.init(api_key=settings.pinecone_api_key, environment=settings.pinecone_env)
            if self.index_name not in pinecone.list_indexes():
                pinecone.create_index(self.index_name, dimension=384)
            self.pinecone_index = pinecone.Index(self.index_name)
            self.use_pinecone = True
        else:
            self.vectors = []
            self.metadatas = []
            self.ids = []
            self._nn = None

    def upsert(self, ids: List[str], vectors: List[np.ndarray], metadatas: List[Dict[str, Any]]):
        if self.use_pinecone:
            items = [(i, v.tolist(), m) for i, v, m in zip(ids, vectors, metadatas)]
            self.pinecone_index.upsert(items)
        else:
            for i, v, m in zip(ids, vectors, metadatas):
                self.ids.append(i)
                self.vectors.append(np.array(v))
                self.metadatas.append(m)
            self._rebuild_index()

    def _rebuild_index(self):
        if not _HAS_SKLEARN:
            return
        if len(self.vectors) == 0:
            self._nn = None
            return
        X = np.vstack(self.vectors)
        self._nn = NearestNeighbors(n_neighbors=min(10, len(X)), metric='cosine')
        self._nn.fit(X)

    def query(self, vector: np.ndarray, top_k: int = 3):
        if self.use_pinecone:
            resp = self.pinecone_index.query(vector.tolist(), top_k=top_k, include_metadata=True, include_values=False)
            results = []
            for match in resp['matches']:
                results.append({
                    'id': match['id'],
                    'score': match['score'],
                    'metadata': match.get('metadata', {})
                })
            return results
        else:
            if self._nn is None:
                return []
            dist, idx = self._nn.kneighbors([vector], n_neighbors=min(top_k, len(self.vectors)))
            results = []
            for d, i in zip(dist[0], idx[0]):
                results.append({'id': self.ids[i], 'score': float(1 - d), 'metadata': self.metadatas[i]})
            return results

    def fetch_by_id(self, id: str):
        if self.use_pinecone:
            resp = self.pinecone_index.fetch([id])
            return resp['vectors'].get(id)
        else:
            try:
                i = self.ids.index(id)
                return {'id': id, 'metadata': self.metadatas[i], 'vector': self.vectors[i].tolist()}
            except ValueError:
                return None


# Singleton instance for app usage
_store = None

def get_vector_store():
    global _store
    if _store is None:
        _store = VectorStore()
    return _store
