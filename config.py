from pathlib import Path

STORE_DIR = Path(__file__).parent / "vector_store"
EMBED_MODEL = "all-MiniLM-L6-v2"
LLM_MODEL = "openai/gpt-oss-120b"
TOP_K = 5
MIN_SCORE = 0.20
NOT_FOUND = "I couldn't find this in the university documents"
