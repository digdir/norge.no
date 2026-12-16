from unittest.mock import patch

import pytest
from langchain_core.documents import Document
from langchain_core.embeddings import DeterministicFakeEmbedding
from langchain_core.vectorstores import InMemoryVectorStore

from src.dependencies import vector_store

@pytest.fixture
def store_path(tmp_path):
    path = str(tmp_path / "db" / "vector_store.json")
    vector_store.get_vector_store.cache_clear()
    with patch.object(vector_store, "VECTOR_STORE_PATH", path), \
         patch.object(vector_store, "get_embeddings", return_value=DeterministicFakeEmbedding(size=16)):
        yield path
    vector_store.get_vector_store.cache_clear()

def test_loads_saved_documents(store_path):
    docs = [Document(page_content=text, metadata={"article_title": text}) for text in ("første", "andre")]
    InMemoryVectorStore.from_documents(docs, DeterministicFakeEmbedding(size=16)).dump(store_path)

    [result] = vector_store.get_vector_store().similarity_search("andre", k=1)

    assert result.page_content == "andre"
    assert result.metadata == {"article_title": "andre"}

def test_missing_file_gives_empty_store(store_path):
    assert vector_store.get_vector_store().similarity_search("andre") == []
