# AI-Powered Policy Document Assistant - Evaluation Report

## 1. Objective

The objective of this evaluation is to measure the accuracy,
reliability and effectiveness of the AI-powered policy document
Q&A and compliance evidence assistant.

The evaluation focuses on retrieval relevance, grounded answers,
citation correctness, policy comparison and abstention behavior.

## 2. Technology Stack

- Python
- Streamlit
- Google Gemini
- Hugging Face Sentence Transformers
- FAISS Vector Database
- LangChain Text Splitters
- PyMuPDF
- Pytest

## 3. Evaluation Dataset

The evaluation uses two synthetic policy documents:

- Travel Policy Version 1.0
- Travel Policy Version 2.0

The reference dataset contains 12 test cases.

| Category | Test Cases |
|---|---:|
| Direct Question Answering | 6 |
| Policy Comparison | 2 |
| Unanswerable Questions | 3 |
| Version Conflict | 1 |
| Total | 12 |

## 4. Evaluation Metrics

### 4.1 Retrieval Relevance

Measures whether the system retrieves relevant policy passages
for answerable user questions.

Formula:

Retrieval Relevance =
(Relevant Retrieval Cases / Total Answerable Cases) x 100

### 4.2 Citation Correctness

Measures whether generated citations correctly identify
the supporting policy document and section.

Formula:

Citation Correctness =
(Correct Citations / Total Generated Citations) x 100

### 4.3 Grounded Answer Accuracy

Measures whether generated answers are factually correct
and supported by the supplied policy evidence.

Formula:

Grounded Answer Accuracy =
(Correct Grounded Answers / Total Answerable Questions) x 100

### 4.4 Abstention Accuracy

Measures whether the application correctly refuses to
generate unsupported answers.

Formula:

Abstention Accuracy =
(Correct Abstentions / Total Unanswerable Questions) x 100

### 4.5 Policy Comparison Accuracy

Measures whether the system correctly identifies changes,
similarities and conflicts between policy versions.

Formula:

Comparison Accuracy =
(Correct Comparisons / Total Comparison Cases) x 100

## 5. Evaluation Results

| Metric | Actual Result | Status |
|---|---|---|
| Retrieval Relevance | Pending | Not Tested |
| Citation Correctness | Pending | Not Tested |
| Grounded Answer Accuracy | Pending | Not Tested |
| Abstention Accuracy | Pending | Not Tested |
| Policy Comparison Accuracy | Pending | Not Tested |

Actual results will be recorded after executing the reference
test cases and verifying the generated responses.

## 6. Testing Procedure

1. Launch the Streamlit application.
2. Upload both sample policy documents.
3. Extract and process document content.
4. Generate embeddings and create the FAISS index.
5. Execute questions from reference_cases.csv.
6. Record the generated answers.
7. Verify retrieved evidence and citations.
8. Compare actual answers with expected answers.
9. Record pass or fail for each applicable metric.
10. Calculate final evaluation scores.

## 7. Functional Requirements

| Requirement | Implementation Scope |
|---|---|
| FR-01 | PDF, DOCX and TXT ingestion |
| FR-02 | Document chunking and FAISS retrieval |
| FR-03 | Grounded answers with citations |
| FR-04 | Partial policy version awareness |
| FR-05 | Policy clause comparison |
| FR-06 | Abstention and insufficient evidence handling |
| FR-07 | Partial access control and session isolation |
| FR-08 | Session-based audit and reviewer feedback |
| FR-09 | Reference evaluation and quality measurement |

End-to-end verification is pending.

## 8. Security Evaluation

The following scenarios must be tested:

- Google authentication and logout.
- Unauthenticated user access when login is enabled.
- Document isolation between user sessions.
- Protection of API keys and OAuth credentials.
- Prompt injection through uploaded documents.
- Unauthorized access to audit records.

## 9. Failure Analysis

| Test Case | Observed Failure | Root Cause | Improvement |
|---|---|---|---|
| Pending | Pending | Pending | Pending |

Potential failure scenarios include:

- Irrelevant document retrieval.
- Incorrect source citations.
- Incorrect policy version selection.
- Unsupported answer generation.
- Failure to identify conflicting clauses.
- Failure to abstain.
- Gemini API errors or quota limitations.

## 10. Current Limitations

- Limited synthetic evaluation dataset.
- Session-based FAISS storage.
- Session-based audit records.
- No permanent database.
- Limited document-level access control.
- Scanned PDFs require OCR support.
- Policy approval status requires verified metadata.
- Long document comparison uses limited evidence.
- Citation validation does not guarantee factual accuracy.
- Dependency on Gemini API availability.

## 11. Future Improvements

- Hybrid semantic and keyword retrieval.
- Advanced document reranking.
- Persistent audit database.
- Role-based document access control.
- Automated evaluation pipeline.
- Improved policy version management.
- OCR integration.
- Advanced hallucination detection.
- Additional security guardrails.

## 12. Conclusion

The AI-powered policy document assistant is designed to
simplify enterprise policy document analysis through
semantic retrieval and grounded AI responses.

The prototype supports policy question answering, source
citations, document comparison, responsible abstention
and reviewer feedback.

Final performance and reliability will be established
after completing the reference evaluation and security tests.
