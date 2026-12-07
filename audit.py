import uuid
from datetime import datetime, timezone
import streamlit as st


def get_audit_logs():
    if "audit_logs" not in st.session_state:
        st.session_state.audit_logs = []

    return st.session_state.audit_logs


def log_query(question, result):
    query_id = str(uuid.uuid4())

    record = {
        "query_id": query_id,
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(),
        "question": question,
        "answer": result.get("answer", ""),
        "status": result.get("status", "ERROR"),
        "citations": result.get("citations", []),
        "retrieved_evidence": result.get(
            "retrieved_evidence", []
        ),
        "abstained": result.get("abstained", False),
        "feedback": None
    }

    get_audit_logs().append(record)

    return query_id


def save_feedback(query_id, rating, comments=""):
    for record in get_audit_logs():
        if record["query_id"] == query_id:
            record["feedback"] = {
                "rating": rating,
                "comments": comments
            }
            return True

    return False
