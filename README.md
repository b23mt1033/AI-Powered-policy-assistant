# AI-Powered Policy Assistant

### Policy Document Q&A and Compliance Evidence Assistant

Developed for the HCLTech Future Ready AI Engineer Hackathon — Use Case 2.

## Project Overview

The AI-Powered Policy Assistant is an intelligent document-based application that helps employees and auditors retrieve policy information, compare policy documents and verify answers using supporting evidence.

The application uses Retrieval-Augmented Generation (RAG), Google Gemini, Sentence Transformers and FAISS to generate accurate, context-aware responses based on uploaded policy documents.

Instead of manually searching lengthy documents, users can ask questions in natural language and receive answers with source citations.

The system also handles unsupported questions by abstaining when sufficient evidence is unavailable.

## Problem Statement

Organizations maintain multiple policy documents, SOPs and compliance guidelines. Manually searching these documents creates several challenges:

- Time-consuming information retrieval.
- Difficulty identifying relevant policy clauses.
- Confusion between different policy versions.
- Risk of unsupported AI-generated answers.
- Lack of traceable evidence.
- Difficulty maintaining audit records.

Our solution addresses these challenges through an intelligent, evidence-grounded policy assistant.

## Key Features

- Multiple PDF, DOCX and TXT document uploads.
- Automatic document text extraction.
- Policy metadata and version extraction.
- Semantic search using vector embeddings.
- FAISS-based document retrieval.
- Google Gemini-powered question answering.
- Source citations with document names and page references.
- Policy clause and version comparison.
- Insufficient evidence detection and abstention.
- User feedback collection.
- Session-based audit history.
- Evaluation dashboard.
- Downloadable audit and evaluation records.
- Optional Google authentication.
- Cloud deployment using Streamlit.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Large Language Model | Google Gemini |
| LLM Integration | Google Gen AI SDK |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | FAISS |
| Embedding Framework | Sentence Transformers |
| Document Processing | PyMuPDF and python-docx |
| Text Chunking | LangChain |
| Authentication | Google OAuth / Streamlit OIDC |
| Session Management | Streamlit Session State |
| Testing | Pytest |
| Deployment | Streamlit Community Cloud |
| Version Control | Git and GitHub |

## Live Application

[Launch AI-Powered Policy Assistant](https://ai-powered-policy-assistant-x6rabbrtsywh2vms3dzfhh.streamlit.app)

## High-Level Design (HLD)

The application follows a modular Retrieval-Augmented Generation architecture.

```mermaid
flowchart TD
    A[User] --> B[Streamlit User Interface]
    B --> C[Document Upload]
    C --> D[Document Ingestion]
    D --> E[Metadata Extraction]
    E --> F[Text Chunking]
    F --> G[Sentence Transformer Embeddings]
    G --> H[FAISS Vector Database]

    B --> I[User Question]
    I --> J[Query Embedding]
    J --> K[Similarity Search]
    H --> K

    K --> L{Sufficient Evidence?}

    L -->|No| M[Abstain from Answering]
    L -->|Yes| N[Google Gemini LLM]

    N --> O[Response and Citation Validation]
    O --> P[Grounded Answer with Sources]

    B --> Q[Policy Comparison]
    H --> Q
    Q --> N

    P --> R[Audit and Feedback]
    M --> R
    R --> S[Evaluation Dashboard]
```

## Low-Level Design (LLD)

The application is divided into independent Python modules to improve maintainability, testing and scalability.

| Module | Responsibility |
|---|---|
| app.py | Main Streamlit interface and application workflow |
| config.py | API keys, model configuration and retrieval settings |
| auth.py | Google authentication and demo mode |
| ingestion.py | Document extraction, metadata extraction and chunking |
| embeddings.py | Loading the embedding model and generating vectors |
| vector_store.py | FAISS indexing and semantic similarity search |
| rag_pipeline.py | Evidence retrieval, Gemini integration and grounded answers |
| comparison.py | Comparison of selected policy documents |
| audit.py | Query logging, audit history and feedback management |
| requirements.txt | Application dependencies |
| evaluation/ | Reference questions and evaluation reports |
| tests/ | Application unit tests |

## Project Structure

```text
AI-Powered-policy-assistant/
│
├── app.py
├── auth.py
├── config.py
├── ingestion.py
├── embeddings.py
├── vector_store.py
├── rag_pipeline.py
├── comparison.py
├── audit.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── .streamlit/
│   ├── config.toml
│   └── secrets.example.toml
│
├── samples/
│   ├── leave_policy.txt
│   ├── travel_policy_v1.txt
│   └── travel_policy_v2.txt
│
├── evaluation/
│   ├── reference_cases.csv
│   └── report.md
│
└── tests/
    ├── test_ingestion.py
    ├── test_retrieval.py
    ├── test_rag.py
    └── test_ui.py
```

## Application Workflow

### 1. Document Ingestion

Users upload policy documents in PDF, DOCX or TXT format.

The ingestion module extracts:

- Document content.
- File name.
- Policy version.
- Effective date.
- Page numbers.
- Section information.

Unavailable metadata is marked as unknown instead of being invented.

### 2. Document Chunking

Large documents are divided into smaller text chunks.

The application uses overlapping chunks to preserve contextual information across consecutive passages.

Default configuration:

- Chunk size: 650 characters.
- Chunk overlap: 100 characters.

This improves retrieval and reduces the amount of irrelevant information sent to the language model.

### 3. Embedding Generation

Each document chunk is converted into a numerical vector using the Sentence Transformer model:

```text
sentence-transformers/all-MiniLM-L6-v2
```

The model represents text using semantic embeddings, allowing the application to understand the meaning of questions instead of relying only on keyword matching.

### 4. Vector Indexing

The generated embeddings are stored in a FAISS vector index.

FAISS enables efficient similarity search across document chunks.

Each vector is associated with metadata such as document name, version, page number and original text.

### 5. Query Processing

When a user asks a question:

1. The question is converted into an embedding.
2. FAISS searches for semantically similar document chunks.
3. The most relevant chunks are retrieved.
4. A similarity threshold filters weak evidence.
5. Relevant evidence is passed to Google Gemini.

### 6. Grounded Answer Generation

Google Gemini receives the user question and retrieved policy evidence.

The model is instructed to:

- Answer using supplied evidence only.
- Avoid unsupported assumptions.
- Include valid source citations.
- Identify conflicting information.
- Abstain when sufficient information is unavailable.

The generated response is validated before being displayed to the user.

Source-ID validation reduces invalid citations, but does not guarantee that every generated claim is factually correct.

### 7. Source Citations

Each supported answer includes references to the original document passages.

Citation information includes:

- Document name.
- Page number.
- Policy version.
- Section name, where available.
- Original supporting text.

This improves transparency and allows users to verify generated answers.

## Policy Comparison

The application allows users to select two policy documents and compare them.

The comparison module identifies:

- Changes in policy clauses.
- Changes in deadlines.
- Changes in financial limits.
- Newly introduced rules.
- Modified approval procedures.
- Similarities between policies.
- Potential conflicts.
- Policy version differences.

### Example Comparison

Consider two versions of a Travel and Expense Policy.

| Policy Clause | Version 1.0 | Version 2.0 |
|---|---|---|
| Reimbursement Deadline | 30 days | 15 days |
| Receipt Threshold | INR 500 | INR 200 |
| Hotel Reimbursement | INR 4,000 | INR 5,500 |
| Daily Meal Allowance | INR 800 | INR 1,200 |

The application generates a detailed comparison with citations from both policy documents.

It also identifies when two selected documents belong to different policy categories and avoids treating unrelated policies as successive versions.

## No-Answer Handling

The application is designed to reduce hallucinations through evidence-based abstention.

If the uploaded documents do not contain sufficient information, the system returns an insufficient-evidence response.

Example:

**Question:**

What is the employee retirement age?

**Response:**

The uploaded policies do not provide sufficient evidence to answer this question.

This prevents the language model from inventing unsupported organizational policies.

## Audit and Feedback

The application maintains session-based audit records for user queries.

Each record contains:

- Unique query ID.
- Timestamp.
- User question.
- Generated answer.
- Response status.
- Retrieved evidence.
- Source citations.
- Abstention status.
- User feedback.
- Additional comments.

Users can provide Helpful or Not Helpful feedback and download audit records in JSON format.

This supports transparency, reproducibility and evaluation.

## Evaluation Dashboard

The evaluation dashboard displays:

- Total queries.
- Successfully answered questions.
- Abstained questions.
- Error responses.
- Downloadable evaluation records.

The application supports reference-based evaluation using the following metrics.

| Metric | Description |
|---|---|
| Retrieval Relevance | Whether the required policy evidence was retrieved |
| Citation Correctness | Whether citations support the corresponding answer |
| Grounded Answer Accuracy | Whether generated answers are correct and supported by evidence |
| Abstention Accuracy | Whether unsupported questions are correctly rejected |
| Error Rate | Percentage of queries resulting in processing errors |

### Evaluation Formulas

```text
Retrieval Relevance =
(Answerable cases with required evidence retrieved /
 Total answerable cases evaluated) × 100

Citation Correctness =
(Correct supporting citations /
 Total citations reviewed) × 100

Grounded Answer Accuracy =
(Correct evidence-supported answers /
 Total answerable test cases) × 100

Abstention Accuracy =
(Correct abstentions /
 Total intentionally unanswerable questions) × 100

Error Rate =
(Error responses / Total queries) × 100
```

### Recorded Prototype Results

The following results were obtained from an initial exported evaluation session.

| Metric | Observed Result |
|---|---|
| Indexed Documents | 3 |
| Indexed Chunks | 19 |
| Total Queries | 4 |
| Answered Queries | 2 |
| Abstained Queries | 1 |
| Error Responses | 1 |
| Audit Records | 4 |
| Helpful Feedback | 2 out of 2 |
| Non-error Response Rate | 75% |

These results represent an initial functional testing session, not the overall accuracy of the application.

One comparison request initially failed due to an invalid JSON response and succeeded when retried.

Additional no-answer and evaluation checks have been reported as completed by the development team. Full reference-based results should be included in the final evaluation report.

## Functional Requirements

| ID | Requirement | Implementation Status |
|---|---|---|
| FR-01 | Document Ingestion | Implemented |
| FR-02 | Indexing and Retrieval | Implemented |
| FR-03 | Grounded Question Answering | Implemented |
| FR-04 | Policy Version Awareness | Partially Implemented |
| FR-05 | Policy Clause Comparison | Implemented |
| FR-06 | No-Answer Handling | Implemented |
| FR-07 | Document-Level Access Control | Pending Enhancement |
| FR-08 | Audit and Feedback | Implemented |
| FR-09 | Evaluation Metrics | Implemented and team-tested; full measured results to be documented |

## Installation and Setup

### Prerequisites

- Python 3.11
- Git
- Google Gemini API Key
- Internet connection

### Step 1: Clone the Repository

```bash
git clone https://github.com/b23mt1033/AI-Powered-policy-assistant.git
```

```bash
cd AI-Powered-policy-assistant
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

For Windows:

```bash
.venv\Scripts\activate
```

For macOS and Linux:

```bash
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
MODEL_NAME=gemini-3.5-flash-lite
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
TOP_K=3
SIMILARITY_THRESHOLD=0.30
AUTH_ENABLED=false
```

Obtain a Gemini API key from:

https://aistudio.google.com/api-keys

The configured Gemini model must be available to your API project.

Never commit actual API keys or OAuth credentials to GitHub.

### Step 5: Run the Application

```bash
streamlit run app.py
```

Open the application at:

```text
http://localhost:8501
```

## Streamlit Cloud Deployment

1. Push the project to GitHub.
2. Open Streamlit Community Cloud.
3. Select the GitHub repository.
4. Select the main branch.
5. Set the main application file to `app.py`.
6. Configure the application secrets.
7. Deploy the application.

### Streamlit Secrets Configuration

```toml
GEMINI_API_KEY = "YOUR_ACTUAL_API_KEY"
MODEL_NAME = "gemini-3.5-flash-lite"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
TOP_K = "3"
SIMILARITY_THRESHOLD = "0.30"
AUTH_ENABLED = "false"
```

Deployment platform:

https://share.streamlit.io/

## Google Authentication

The application supports optional Google authentication through Streamlit OIDC.

Configure a Google OAuth client and add the following configuration to the private Streamlit secrets.

```toml
[auth]
redirect_uri = "https://YOUR-APP.streamlit.app/oauth2callback"
cookie_secret = "YOUR_RANDOM_COOKIE_SECRET"

[auth.google]
client_id = "YOUR_GOOGLE_CLIENT_ID"
client_secret = "YOUR_GOOGLE_CLIENT_SECRET"
server_metadata_url = "https://accounts.google.com/.well-known/openid-configuration"
```

Set `AUTH_ENABLED` to `"true"` after completing OAuth configuration.

Google authentication provides user identity verification. Document-level role-based authorization is a planned enhancement.

## Application Demonstration

### Scenario 1: Direct Question Answering

Upload the synthetic Sample Employee Leave Policy PDF.

**Question:**

How many annual leave days are employees entitled to per year?

**Expected Answer:**

Employees are entitled to 18 days of paid annual leave per calendar year.

**Source:**

Sample Employee Leave Policy, Page 1.

Note: This demonstration PDF is different from the repository's sample leave_policy.txt file, which contains different leave entitlement values.

### Scenario 2: Policy Comparison

Upload:

- travel_policy_v1.txt
- travel_policy_v2.txt

Select both documents in the Compare Policies tab.

The application identifies changes in reimbursement deadlines, hotel allowances, meal allowances and approval procedures.

### Scenario 3: Insufficient Evidence

**Question:**

What is the company's annual revenue?

**Expected Response:**

The uploaded policies do not provide sufficient evidence to answer this question.

### Scenario 4: Audit and Feedback

- Submit a policy question.
- Review the generated answer and citations.
- Provide Helpful or Not Helpful feedback.
- Open the Audit & Feedback tab.
- Download the audit report.

### Scenario 5: Evaluation

- Open the Evaluation dashboard.
- Review query statistics.
- Download evaluation records.
- Compare generated answers against reference answers.

## Testing

Run unit tests using:

```bash
python -m pytest tests -v
```

The testing strategy covers:

- Document ingestion.
- Metadata extraction.
- Embedding generation.
- Semantic retrieval.
- Grounded answer generation.
- Citation validation.
- Insufficient evidence handling.
- Application configuration.
- User interface validation.

Reference questions are maintained in:

```text
evaluation/reference_cases.csv
```

## Security Considerations

- API keys are stored securely using environment variables and Streamlit Secrets.
- Credentials must never be committed to GitHub.
- Uploaded documents are processed within the application session.
- Relevant document passages are sent to Google Gemini for answer generation.
- Unknown policy metadata is explicitly identified.
- Unsupported answers are rejected when sufficient evidence is unavailable.
- Source citations allow users to verify generated responses.
- Only public, synthetic or appropriately de-identified documents should be used in the prototype.

## Error Handling

The application handles common errors such as:

- Invalid or missing Gemini API keys.
- Unsupported document formats.
- Empty documents.
- Insufficient retrieval evidence.
- Invalid model configuration.
- API quota exhaustion.
- Gemini server timeouts.
- Invalid JSON responses.
- Duplicate policy comparison selections.

API errors are displayed without exposing confidential credentials.

## Current Limitations

- Scanned PDFs without a text layer require OCR.
- FAISS indexes are maintained within the current application session.
- Audit records are session-based.
- Document-level authorization requires further implementation.
- Policy approval and version prioritization require further enhancement.
- Metadata extraction supports limited formatting patterns.
- Policy comparison currently processes a limited number of chunks per document.
- Generated responses depend on document quality and retrieved evidence.
- API availability and rate limits can affect response time.
- Citation validation does not eliminate every possible hallucination.

## Future Enhancements

- Role-based document access control.
- Administrator and employee dashboards.
- Permanent audit storage using SQLite or PostgreSQL.
- Persistent vector database storage.
- Advanced policy version management.
- Automatic approved-version identification.
- OCR support for scanned documents.
- Hybrid search and document reranking.
- Conversational memory.
- Automated reference-based evaluation.
- Automatic fallback between available language models.
- Integration with enterprise document management systems.

## Project Benefits

- Reduces manual policy searching.
- Improves employee access to organizational knowledge.
- Supports evidence-based decision-making.
- Provides transparent source references.
- Reduces unsupported AI-generated responses.
- Simplifies policy comparison.
- Improves audit traceability.
- Provides a modular foundation for enterprise knowledge assistants.

## Conclusion

The AI-Powered Policy Assistant demonstrates how Retrieval-Augmented Generation can improve organizational policy discovery, document comparison and compliance evidence retrieval.

By combining semantic search, FAISS, Google Gemini and an interactive Streamlit interface, the application provides an efficient and transparent approach to policy-based question answering.

The system prioritizes evidence-grounded responses, traceability and responsible AI usage rather than unsupported automated decisions.

## Disclaimer

This application is a hackathon prototype intended for informational and demonstration purposes.

It does not provide binding legal advice, compliance approval or organizational policy authorization.

## Developed For

HCLTech Future Ready AI Engineer Hackathon

Use Case 2: AI-Powered Policy Document Q&A and Compliance Evidence Assistant.

**Built with Python, Streamlit, Google Gemini, FAISS and Retrieval-Augmented Generation.**
