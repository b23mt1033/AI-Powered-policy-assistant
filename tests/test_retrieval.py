import faiss
import numpy as np
import pytest

import vector_store


class MockSession(dict):

    def __getattr__(self, name):
        return self[name]

    def __setattr__(self, name, value):
        self[name] = value


@pytest.fixture(autouse=True)
def setup_store(monkeypatch):

    monkeypatch.setattr(
        vector_store.st,
        "session_state",
        MockSession()
    )

    def mock_embeddings(texts):

        vectors = []

        for text in texts:

            if "travel" in text.lower():
                vectors.append([1.0, 0.0])
            else:
                vectors.append([0.0, 1.0])

        return np.array(
            vectors,
            dtype=np.float32
        )

    monkeypatch.setattr(
        vector_store,
        "embed_texts",
        mock_embeddings
    )


def sample_chunks():

    return [
        {
            "chunk_id": "chunk_1",
            "document_id": "doc_1",
            "filename": "travel.txt",
            "text": "Travel reimbursement policy"
        },
        {
            "chunk_id": "chunk_2",
            "document_id": "doc_2",
            "filename": "leave.txt",
            "text": "Employee leave policy"
        }
    ]


def test_faiss_index():

    index = faiss.IndexFlatIP(2)

    vectors = np.array(
        [[1.0, 0.0], [0.0, 1.0]],
        dtype=np.float32
    )

    index.add(vectors)

    assert index.ntotal == 2


def test_semantic_search():

    vector_store.build_or_update_index(
        sample_chunks()
    )

    results = vector_store.search(
        "travel",
        k=1
    )

    assert len(results) == 1
    assert results[0]["chunk_id"] == "chunk_1"
    assert results[0]["score"] > 0.9


def test_duplicate_prevention():

    chunks = sample_chunks()

    vector_store.build_or_update_index(chunks)
    vector_store.build_or_update_index(chunks)

    assert len(vector_store.get_all_chunks()) == 2


def test_empty_index():

    results = vector_store.search("travel")

    assert results == []


def test_clear_index():

    vector_store.build_or_update_index(
        sample_chunks()
    )

    vector_store.clear_index()

    assert vector_store.get_all_chunks() == []
    assert vector_store.search("travel") == []
