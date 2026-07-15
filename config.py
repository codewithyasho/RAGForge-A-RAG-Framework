"""
config.py
Project configuration
"""

import os
from dotenv import load_dotenv

load_dotenv()

# ==============================
# API Keys
# ==============================

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# ==============================
# Admin
# ==============================

ADMIN_KEY = os.getenv("ADMIN_KEY", "admin_secret_key_123")

# ==============================
# Rate Limiting
# ==============================

DAILY_LIMIT = 10

# ==============================
# Cache
# ==============================

RESPONSE_CACHE_DIR = "./response_cache"
USER_CACHE_DIR = "./user_cache"


# ==========================================
# RAG CONFIGURATION
# ==========================================

DATA_PATH = "rag/data/data.txt"

FAISS_PATH = "rag/faiss_index"

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

CHUNK_SIZE = 800

CHUNK_OVERLAP = 100

SEARCH_TYPE = "mmr"

TOP_K = 3

FETCH_K = 5

LAMBDA_MULT = 0.5


# =======================================
# LLM
# =======================================

PRIMARY_MODEL = "ollama/llama3.2:latest"

FALLBACK_MODELS = [

    "groq/llama-3.1-8b-instant",

    "mistralai/mistral-small-latest",

]

TEMPERATURE = 0.2

MAX_RETRIES = 3

TIMEOUT = 30
