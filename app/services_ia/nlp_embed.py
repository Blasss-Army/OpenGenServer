from functools import lru_cache
from sentence_transformers import SentenceTransformer


EMBED_MODEL_ID = "sentence-transformers/all-MiniLM-L6-v2" # rápido y ligero


@lru_cache(maxsize=1)
def _load_embedder():
    return SentenceTransformer(EMBED_MODEL_ID)


def embed(texts: list[str]) -> list[list[float]]:
    model = _load_embedder()
    vecs = model.encode(texts, normalize_embeddings=True)
    return vecs.tolist()