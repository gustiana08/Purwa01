"""Konfigurasi bot - load dari environment variables."""
import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
CLAUDE_MODEL = os.getenv("CLAUDE_MODEL", "claude-opus-4-7")
SYSTEM_PROMPT = os.getenv(
    "SYSTEM_PROMPT",
    "Lo adalah asisten AI yang ramah dan helpful. Jawab dalam bahasa Indonesia yang santai tapi sopan.",
)

# Batasi history biar hemat token
MAX_HISTORY_MESSAGES = int(os.getenv("MAX_HISTORY_MESSAGES", "20"))
MAX_TOKENS = int(os.getenv("MAX_TOKENS", "2048"))


def validate() -> None:
    """Pastikan env vars wajib udah di-set."""
    missing = []
    if not TELEGRAM_BOT_TOKEN:
        missing.append("TELEGRAM_BOT_TOKEN")
    if not ANTHROPIC_API_KEY:
        missing.append("ANTHROPIC_API_KEY")
    if missing:
        raise RuntimeError(
            f"Env var berikut belum di-set: {', '.join(missing)}. "
            "Copy .env.example jadi .env dan isi nilainya."
        )
