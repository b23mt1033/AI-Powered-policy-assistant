import re
import hashlib
from pathlib import Path

import fitz
from docx import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


def extract_metadata(text):

    version = re.search(
        r"version\s*[:\-]?\s*(\d+(?:\.\d+)*)",
        text,
        re.IGNORECASE
    )

    date = re.search(
        r"effective date\s*[:\-]?\s*(\d{4}-\d{2}-\d{2})",
        text,
        re.IGNORECASE
    )

    return {
        "version": version.group(1) if version else "Unknown",
        "effective_date": date.group(1) if date else "Unknown"
    }


def load_document(file_path: str) -> list:

    path = Path(file_path)
    extension = path.suffix.lower()

    records = []

    # PDF extraction
    if extension == ".pdf":

        with fitz.open(str(path)) as doc:

            for page_number, page in enumerate(doc, start=1):

                text = page.get_text()

                if text.strip():

                    records.append({
                        "text": text,
                        "page": page_number
                    })

    # DOCX extraction
    elif extension == ".docx":

        doc = Document(str(path))

        text = "\n".join(
            paragraph.text
            for paragraph in doc.paragraphs
        )

        records.append({
            "text": text,
            "page": None
        })

    # TXT extraction
    elif extension == ".txt":

        text = path.read_text(
            encoding="utf-8",
            errors="replace"
        )

        records.append({
            "text": text,
            "page": None
        })

    else:

        raise ValueError("Unsupported file format")

    records = [
        record for record in records
        if record["text"].strip()
    ]

    if not records:
        raise ValueError("No readable text found")

    full_text = "\n".join(
        record["text"] for record in records
    )

    metadata = extract_metadata(full_text)

    document_id = hashlib.sha256(
        path.name.encode() + path.read_bytes()
    ).hexdigest()[:16]

    for record in records:

        record.update({
            "document_id": document_id,
            "filename": path.name,
            "version": metadata["version"],
            "effective_date": metadata["effective_date"]
        })

    return records


def split_documents(documents: list) -> list:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=650,
        chunk_overlap=100,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = []

    for document in documents:

        sections = re.split(
            r"(?im)(?=^section\s+\d+)",
            document["text"]
        )

        counter = 0

        for section in sections:

            if not section.strip():
                continue

            heading = re.match(
                r"(?i)section\s+\d+[^\n]*",
                section.strip()
            )

            section_name = (
                heading.group(0)
                if heading else "Not specified"
            )

            for text in splitter.split_text(section):

                counter += 1

                chunks.append({
                    "chunk_id": (
                        f"{document['document_id']}_"
                        f"{document['page']}_{counter}"
                    ),

                    "document_id": document["document_id"],

                    "text": text,

                    "filename": document["filename"],

                    "page": document["page"],

                    "section": section_name,

                    "version": document["version"],

                    "effective_date": document["effective_date"]
                })

    return chunks
