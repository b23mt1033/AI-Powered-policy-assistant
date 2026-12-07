import pytest

from ingestion import (
    load_document,
    split_documents,
    extract_metadata
)


def test_metadata_extraction():

    text = """
    Travel Policy
    Version: 2.0
    Effective date: 2026-01-01
    """

    metadata = extract_metadata(text)

    assert metadata["version"] == "2.0"
    assert metadata["effective_date"] == "2026-01-01"


def test_text_extraction(tmp_path):

    file = tmp_path / "policy.txt"

    file.write_text(
        "Employees must submit claims within 15 days.",
        encoding="utf-8"
    )

    documents = load_document(str(file))

    assert len(documents) > 0
    assert "15 days" in documents[0]["text"]


def test_document_chunking(tmp_path):

    file = tmp_path / "policy.txt"

    file.write_text(
        "Section 1: Travel Policy\n"
        "Employees must submit claims within 15 days.",
        encoding="utf-8"
    )

    documents = load_document(str(file))
    chunks = split_documents(documents)

    assert len(chunks) > 0
    assert "chunk_id" in chunks[0]
    assert "document_id" in chunks[0]
    assert "filename" in chunks[0]
    assert "section" in chunks[0]
    assert "text" in chunks[0]


def test_unsupported_file(tmp_path):

    file = tmp_path / "policy.csv"

    file.write_text("sample,data")

    with pytest.raises(ValueError):
        load_document(str(file))


def test_empty_document(tmp_path):

    file = tmp_path / "empty.txt"

    file.write_text("")

    with pytest.raises(ValueError):
        load_document(str(file))
