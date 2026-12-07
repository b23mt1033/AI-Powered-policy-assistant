import os
from pathlib import Path
from dotenv import load_dotenv


# Project root directory
BASE_DIR = Path(__file__).resolve().parent

# Load local environment variables
load_dotenv(BASE_DIR / ".env")


# ------------------------------------------
# GEMINI CONFIGURATION
# ------------------------------------------

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

MODEL_NAME = os.getenv(
    "MODEL_NAME",
    "gemini-2.5-flash"
)


# ------------------------------------------
# EMBEDDING CONFIGURATION
# ------------------------------------------

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "sentence-transformers/all-MiniLM-L6-v2"
)


# ------------------------------------------
# RETRIEVAL CONFIGURATION
# ------------------------------------------

TOP_K = int(os.getenv("TOP_K", "5"))

SIMILARITY_THRESHOLD = float(
    os.getenv("SIMILARITY_THRESHOLD", "0.30")
)

CHUNK_SIZE = 650

CHUNK_OVERLAP = 100


# ------------------------------------------
# AUTHENTICATION CONFIGURATION
# ------------------------------------------

AUTH_ENABLED = (
    os.getenv("AUTH_ENABLED", "false").lower() == "true"
)


# ------------------------------------------
# DIRECTORY CONFIGURATION
# ------------------------------------------

UPLOAD_DIR = BASE_DIR / "data" / "uploads"

INDEX_DIR = BASE_DIR / "storage" / "faiss_index"


def ensure_dirs():

    UPLOAD_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    INDEX_DIR.mkdir(
        parents=True,
        exist_ok=True
    )
