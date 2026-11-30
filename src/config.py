
from pathlib import Path
import os

from dotenv import load_dotenv


# 1. Find the project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent


# 2. Load environment variables from the .env file
load_dotenv(PROJECT_ROOT / ".env")


# 3. LLM configuration
LLM_API_KEY = os.getenv("LLM_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL", "gemini-4-hydrogen")


# 4. Document directories
RAW_DOCUMENTS_DIR = PROJECT_ROOT / "documents" / "raw"
EXTRACTED_DOCUMENTS_DIR = PROJECT_ROOT / "documents" / "extracted"


# 5. Vector database directory
CHROMA_DB_DIR = PROJECT_ROOT / "storage" / "chroma_db"


# 6. Embedding model configuration
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"


# 7. Chunking configuration
CHUNK_SIZE = 500
CHUNK_OVERLAP = 100


# 8. Retrieval configuration
TOP_K = 3
