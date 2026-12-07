import json
import tempfile
from pathlib import Path

import streamlit as st

from auth import require_login
from ingestion import load_document, split_documents
from vector_store import (
    build_or_update_index,
    get_all_chunks,
    clear_index
)
from rag_pipeline import answer_question
from comparison import compare_documents
from audit import log_query, save_feedback, get_audit_logs


# ------------------------------------------
# PAGE CONFIGURATION
# ------------------------------------------

st.set_page_config(
    page_title="Policy AI Assistant",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

require_login()


# ------------------------------------------
# CUSTOM UI STYLING
# ------------------------------------------

st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    .stButton > button {
        border-radius: 8px;
        font-weight: 600;
    }

    [data-testid="stMetric"] {
        border: 1px solid #DCE3ED;
        border-radius: 10px;
        padding: 15px;
    }
</style>
""", unsafe_allow_html=True)


# ------------------------------------------
# APPLICATION HEADER
# ------------------------------------------

st.title("📄 AI-Powered Policy Assistant")

st.caption(
    "Policy Document Q&A and Compliance Evidence Assistant"
)

st.info(
    "Ask policy questions, compare documents and "
    "verify answers using source evidence."
)

st.caption(
    "Prototype only. Use public or synthetic policies. "
    "Answers are not binding compliance decisions."
)


# ------------------------------------------
# DISPLAY GENERATED RESPONSE
# ------------------------------------------

def display_result(result):

    status = result.get("status", "ERROR")

    if status == "ERROR":
        st.error(result["answer"])

    elif result.get("abstained", False):
        st.warning(result["answer"])

    else:
        st.success("Response generated")
        st.markdown(result["answer"])

    st.caption(f"Response status: {status}")

    citations = result.get("citations", [])

    if citations:

        st.subheader("📚 Source Citations")

        for citation in citations:

            title = (
                f"{citation['source_id']} — "
                f"{citation['filename']}"
            )

            with st.expander(title):

                st.write(
                    "Document:",
                    citation["filename"]
                )

                st.write(
                    "Version:",
                    citation.get("version") or "Unknown"
                )

                if citation.get("page") is not None:
                    st.write(
                        "Page:",
                        citation["page"]
                    )

                st.write(
                    "Section:",
                    citation.get("section") or "Not specified"
                )

                st.markdown("**Supporting Evidence**")

                st.text(citation["text"])

    with st.expander("View Retrieved Evidence"):

        for chunk in result.get("retrieved_evidence", []):

            st.markdown(
                f"**{chunk.get('filename', 'Unknown')}**"
            )

            st.write(
                "Section:",
                chunk.get("section", "Not specified")
            )

            if "score" in chunk:
                st.caption(
                    f"Similarity score: {chunk['score']:.3f}"
                )

            st.text(chunk["text"])
            st.divider()


# ------------------------------------------
# SIDEBAR — DOCUMENT INGESTION
# FR-01, FR-02
# ------------------------------------------

with st.sidebar:

    st.header("📁 Policy Management")

    uploaded_files = st.file_uploader(
        "Upload Policy Documents",
        type=["pdf", "docx", "txt"],
        accept_multiple_files=True
    )

    st.caption("Supported formats: PDF, DOCX and TXT")

    if st.button(
        "Process Documents",
        type="primary",
        use_container_width=True
    ):

        if not uploaded_files:

            st.warning("Please upload documents first.")

        else:

            successful = 0

            with st.spinner(
                "Extracting text and generating embeddings..."
            ):

                for uploaded_file in uploaded_files:

                    try:

                        with tempfile.TemporaryDirectory() as directory:

                            safe_name = Path(
                                uploaded_file.name
                            ).name

                            file_path = (
                                Path(directory) / safe_name
                            )

                            file_path.write_bytes(
                                uploaded_file.getvalue()
                            )

                            documents = load_document(
                                str(file_path)
                            )

                            chunks = split_documents(
                                documents
                            )

                            build_or_update_index(chunks)

                            successful += 1

                    except Exception:

                        st.error(
                            f"Failed to process: "
                            f"{uploaded_file.name}"
                        )

            if successful:

                st.success(
                    f"{successful} document(s) processed successfully."
                )

    st.divider()

    chunks = get_all_chunks()

    indexed_documents = {}

    for chunk in chunks:

        indexed_documents[
            chunk["document_id"]
        ] = chunk["filename"]

    st.metric(
        "Indexed Documents",
        len(indexed_documents)
    )

    st.metric(
        "Indexed Chunks",
        len(chunks)
    )

    if indexed_documents:

        st.subheader("Available Documents")

        for filename in indexed_documents.values():

            st.write(f"📄 {filename}")

    if st.button(
        "Clear Document Index",
        use_container_width=True
    ):

        clear_index()

        for key in [
            "last_result",
            "last_query_id",
            "comparison_result",
            "audit_logs"
        ]:

            st.session_state.pop(key, None)

        st.rerun()

    st.divider()

    st.caption(
        "Powered by Hugging Face, FAISS and Gemini"
    )


# ------------------------------------------
# APPLICATION TABS
# ------------------------------------------

qa_tab, compare_tab, audit_tab, evaluation_tab = st.tabs([
    "💬 Policy Q&A",
    "⚖️ Compare Policies",
    "📋 Audit & Feedback",
    "📊 Evaluation"
])


# ------------------------------------------
# TAB 1 — POLICY QUESTION ANSWERING
# FR-03, FR-04, FR-06
# ------------------------------------------

with qa_tab:

    st.subheader("Ask a Policy Question")

    question = st.text_input(
        "Enter your question",
        placeholder="When should employees submit travel claims?"
    )

    if st.button("Get Answer", type="primary"):

        if not question.strip():

            st.warning("Please enter a question.")

        elif not get_all_chunks():

            st.warning(
                "Please upload and process policy documents first."
            )

        else:

            with st.spinner(
                "Retrieving relevant policy evidence..."
            ):

                result = answer_question(question)

                query_id = log_query(
                    question,
                    result
                )

                st.session_state.last_result = result

                st.session_state.last_query_id = query_id

    if "last_result" in st.session_state:

        display_result(
            st.session_state.last_result
        )

        st.divider()

        st.subheader("Answer Feedback")

        with st.form("feedback_form"):

            rating = st.radio(
                "Was this answer helpful?",
                ["Helpful", "Not Helpful"],
                horizontal=True
            )

            comments = st.text_area(
                "Additional Feedback",
                placeholder="Tell us how the answer could be improved."
            )

            submitted = st.form_submit_button(
                "Submit Feedback"
            )

            if submitted:

                saved = save_feedback(
                    st.session_state.last_query_id,
                    rating,
                    comments
                )

                if saved:

                    st.success(
                        "Feedback recorded successfully."
                    )

                else:

                    st.warning(
                        "The corresponding query record was not found."
                    )


# ------------------------------------------
# TAB 2 — POLICY COMPARISON
# FR-05
# ------------------------------------------

with compare_tab:

    st.subheader("Compare Policy Documents")

    st.write(
        "Compare clauses, deadlines, amounts and policy versions."
    )

    document_map = {}

    for chunk in get_all_chunks():

        document_map.setdefault(
            chunk["document_id"],
            []
        ).append(chunk)

    document_ids = list(document_map.keys())

    def document_label(document_id):

        document = document_map[document_id][0]

        return (
            f"{document['filename']} — "
            f"Version {document.get('version', 'Unknown')}"
        )

    if len(document_ids) < 2:

        st.info(
            "Upload at least two policy documents to compare."
        )

    else:

        col1, col2 = st.columns(2)

        with col1:

            first_document = st.selectbox(
                "Select First Policy",
                document_ids,
                format_func=document_label,
                key="first_policy"
            )

        with col2:

            second_document = st.selectbox(
                "Select Second Policy",
                document_ids,
                index=1,
                format_func=document_label,
                key="second_policy"
            )

        if st.button(
            "Compare Policies",
            type="primary"
        ):

            if first_document == second_document:

                st.warning(
                    "Please select two different documents."
                )

            else:

                with st.spinner(
                    "Analyzing policy differences..."
                ):

                    result = compare_documents(
                        document_map[first_document],
                        document_map[second_document]
                    )

                    log_query(
                        f"Compare {document_label(first_document)} "
                        f"and {document_label(second_document)}",
                        result
                    )

                    st.session_state.comparison_result = result

        if "comparison_result" in st.session_state:

            display_result(
                st.session_state.comparison_result
            )


# ------------------------------------------
# TAB 3 — AUDIT AND FEEDBACK
# FR-08
# ------------------------------------------

with audit_tab:

    st.subheader("Audit History")

    st.caption(
        "View questions, answers, citations, "
        "retrieved evidence and feedback."
    )

    logs = get_audit_logs()

    if not logs:

        st.info("No audit records available yet.")

    else:

        st.metric("Total Audit Records", len(logs))

        for record in reversed(logs):

            with st.expander(record["question"]):

                st.write(
                    "Query ID:",
                    record["query_id"]
                )

                st.write(
                    "Timestamp:",
                    record["timestamp"]
                )

                st.write(
                    "Status:",
                    record["status"]
                )

                st.markdown("**Generated Answer**")

                st.write(record["answer"])

                st.markdown("**Reviewer Feedback**")

                st.write(
                    record.get("feedback") or "Not submitted"
                )

                st.write(
                    record.get("comments") or ""
                )

                st.markdown("**Citations**")

                st.json(record["citations"])

                st.markdown("**Retrieved Passages**")

                for passage in record["retrieved_evidence"]:

                    st.text(passage["text"])

                st.divider()

        st.download_button(
            label="Download Audit Report",
            data=json.dumps(
                logs,
                indent=2
            ),
            file_name="audit_report.json",
            mime="application/json"
        )

    st.caption(
        "Audit records are available for the current session only."
    )


# ------------------------------------------
# TAB 4 — EVALUATION
# FR-09
# ------------------------------------------

with evaluation_tab:

    st.subheader("Evaluation Dashboard")

    logs = get_audit_logs()

    total = len(logs)

    answered = sum(
        record["status"] == "ANSWERED"
        for record in logs
    )

    abstained = sum(
        record["status"] == "INSUFFICIENT_EVIDENCE"
        for record in logs
    )

    errors = sum(
        record["status"] == "ERROR"
        for record in logs
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Queries", total)
    c2.metric("Answered", answered)
    c3.metric("Abstained", abstained)
    c4.metric("Errors", errors)

    st.divider()

    st.subheader("Required Evaluation Metrics")

    st.table([
        {
            "Metric": "Retrieval Relevance",
            "Measurement": "Relevant reference passages retrieved"
        },
        {
            "Metric": "Citation Correctness",
            "Measurement": "Citations verified against source documents"
        },
        {
            "Metric": "Grounded Answer Accuracy",
            "Measurement": "Answers supported by policy evidence"
        },
        {
            "Metric": "Abstention Behavior",
            "Measurement": "Correct refusal of unsupported questions"
        }
    ])

    st.info(
        "Accuracy metrics must be calculated using reference "
        "questions and verified expected answers. Session "
        "statistics alone do not represent accuracy."
    )

    st.download_button(
        label="Download Evaluation Records",
        data=json.dumps(
            logs,
            indent=2
        ),
        file_name="evaluation_records.json",
        mime="application/json"
    )


# ------------------------------------------
# FOOTER
# ------------------------------------------

st.divider()

st.caption(
    "AI-Powered Policy Document Q&A and Compliance Evidence Assistant "
    "| HCLTech Hackathon"
)
