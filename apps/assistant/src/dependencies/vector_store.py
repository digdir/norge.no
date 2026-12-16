import logging
import os
from functools import lru_cache

from langchain_core.vectorstores import InMemoryVectorStore

from .embeddings import get_embeddings

logger = logging.getLogger(__name__)

VECTOR_STORE_PATH = os.path.join("db", "vector_store.json")

@lru_cache
def get_vector_store() -> InMemoryVectorStore:
    """
    Load the vector store written by ingest.py. It is loaded once per process,
    so restart the server after running ingest.py again.
    """
    embeddings = get_embeddings()
    if not os.path.exists(VECTOR_STORE_PATH):
        logger.warning(f"No vector store found at '{VECTOR_STORE_PATH}'. Run ingest.py and restart the server.")
        return InMemoryVectorStore(embeddings)
    return InMemoryVectorStore.load(VECTOR_STORE_PATH, embeddings)
