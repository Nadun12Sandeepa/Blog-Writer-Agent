import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ── API Keys ──────────────────────────────────────────────────────────────────
GROQ_API_KEY   = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

# ── Model Settings ────────────────────────────────────────────────────────────
LLM_MODEL      = "llama-3.3-70b-versatile"   # Groq model to use
SEARCH_RESULTS = 5                            # Number of web results to fetch

# ── Temperature Per Agent ─────────────────────────────────────────────────────
# Low temperature = more accurate/factual (good for summarizing)
# High temperature = more creative (good for writing)
SUMMARY_TEMP   = 0.3
BLOG_TEMP      = 0.7
