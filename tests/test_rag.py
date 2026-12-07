import json
from types import SimpleNamespace

import pytest
import rag_pipeline


@pytest.fixture
def evidence():

    return [
        {
            "chunk_id": "chunk_1",
            "document_id": "doc_1",
            "filename": "travel_policy_v2.txt",
            "text": "Claims must be submitted within 15 days.",
            "page": 1,
            "section": "Section 1",
            "version": "2.0",
            "effective_date": "2026-01-01",
            "score": 0.95
        }
    ]


def mock_gemini(monkeypatch, response):

    class MockModels:

        def generate_content(self, **kwargs):

            return SimpleNamespace(
                text=json.dumps(response)
            )

    class MockClient:

        def __init__(self, **kwargs):

            self.models = MockModels()

    monkeypatch.setattr(
        rag_pipeline.genai,
        "Client",
        MockClient
    )

    monkeypatch.setattr(
        rag_pipeline,
        "GEMINI_API_KEY",
        "test-key"
    )


def test_abstention():

    result = rag_pipeline.abstain(
        "Insufficient evidence"
    )

    assert result["abstained"] is True
    assert result["status"] == "INSUFFICIENT_EVIDENCE"
    assert result["citations"] == []


def test_empty_question():

    result = rag_pipeline.answer_question("")

    assert result["abstained"] is True


def test_no_retrieved_evidence(monkeypatch):

    monkeypatch.setattr(
        rag_pipeline,
        "search",
        lambda *args, **kwargs: []
    )

    result = rag_pipeline.answer_question(
        "What is the travel deadline?"
    )

    assert result["abstained"] is True


def test_low_similarity(monkeypatch, evidence):

    evidence[0]["score"] = 0.10

    monkeypatch.setattr(
        rag_pipeline,
        "SIMILARITY_THRESHOLD",
        0.30
    )

    monkeypatch.setattr(
        rag_pipeline,
        "search",
        lambda *args, **kwargs: evidence
    )

    result = rag_pipeline.answer_question(
        "What is the medical allowance?"
    )

    assert result["abstained"] is True


def test_grounded_answer(monkeypatch, evidence):

    mock_gemini(
        monkeypatch,
        {
            "answer": "Claims must be submitted within 15 days. [S1]",
            "source_ids": ["S1"],
            "abstained": False
        }
    )

    result = rag_pipeline.generate_grounded_answer(
        "What is the travel claim deadline?",
        evidence
    )

    assert result["status"] == "ANSWERED"
    assert result["abstained"] is False
    assert "15 days" in result["answer"]
    assert len(result["citations"]) == 1
    assert result["citations"][0]["filename"] == (
        "travel_policy_v2.txt"
    )


def test_invalid_citation(monkeypatch, evidence):

    mock_gemini(
        monkeypatch,
        {
            "answer": "The deadline is 30 days.",
            "source_ids": ["S99"],
            "abstained": False
        }
    )

    result = rag_pipeline.generate_grounded_answer(
        "What is the deadline?",
        evidence
    )

    assert result["abstained"] is True
    assert result["citations"] == []


def test_model_abstention(monkeypatch, evidence):

    mock_gemini(
        monkeypatch,
        {
            "answer": "Insufficient evidence",
            "source_ids": [],
            "abstained": True
        }
    )

    result = rag_pipeline.generate_grounded_answer(
        "What is the remote work allowance?",
        evidence
    )

    assert result["abstained"] is True


def test_missing_api_key(monkeypatch, evidence):

    monkeypatch.setattr(
        rag_pipeline,
        "GEMINI_API_KEY",
        ""
    )

    result = rag_pipeline.generate_grounded_answer(
        "What is the travel deadline?",
        evidence
    )

    assert result["status"] == "ERROR"
