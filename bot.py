"""Telegram chatbot pake Claude Opus 4.7."""
from __future__ import annotations

import logging
from collections import defaultdict, deque
from typing import Deque, Dict

from telegram import Update
from telegram.constants import ChatAction
from telegram.ext import (
    Application,
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

import config
from claude_client import ClaudeChat

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger("purwa-bot")

# History per chat_id. deque auto-trim biar hemat token.
chat_history: Dict[int, Deque[dict]] = defaultdict(
    lambda: deque(maxlen=config.MAX_HISTORY_MESSAGES)
)

claude = ClaudeChat()


async def start(update: Update, _ctx: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    chat_history[update.effective_chat.id].clear()
    await update.message.reply_text(
        f"Halo {user.first_name}! 👋\n\n"
        f"Gua Purwa, AI assistant lu yang didukung Claude Opus 4.7.\n"
        f"Tanya apa aja, gua siap bantu.\n\n"
        f"Commands:\n"
        f"/start - mulai ulang percakapan\n"
        f"/reset - hapus history chat\n"
        f"/help  - bantuan"
    )


async def reset(update: Update, _ctx: ContextTypes.DEFAULT_TYPE) -> None:
    chat_history[update.effective_chat.id].clear()
    await update.message.reply_text("History chat udah gua hapus. Mulai dari awal lagi ya 👌")


async def help_cmd(update: Update, _ctx: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Tinggal kirim pesan aja, gua bakal jawab pake Claude Opus 4.7.\n"
        "Gunakan /reset kalau mau mulai topik baru biar konteks bersih."
    )


async def on_message(update: Update, _ctx: ContextTypes.DEFAULT_TYPE) -> None:
    chat_id = update.effective_chat.id
    user_text = update.message.text

    if not user_text:
        return

    history = chat_history[chat_id]
    history.append({"role": "user", "content": user_text})

    # Kasih indikator "typing..."
    await _ctx.bot.send_chat_action(chat_id=chat_id, action=ChatAction.TYPING)

    try:
        reply = await claude.reply(list(history))
    except Exception as exc:
        logger.exception("Error calling Claude API")
        # Rollback user message biar ga nambah-nambahin history pas error
        history.pop()
        await update.message.reply_text(
            f"Waduh, ada error nih: {exc}\nCoba lagi bentar ya."
        )
        return

    history.append({"role": "assistant", "content": reply})

    # Telegram max message length = 4096 char, split kalau kepanjangan
    for chunk in _split(reply, 4000):
        await update.message.reply_text(chunk)


def _split(text: str, size: int) -> list[str]:
    return [text[i : i + size] for i in range(0, len(text), size)] or [""]


def build_app() -> Application:
    app = ApplicationBuilder().token(config.TELEGRAM_BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("reset", reset))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, on_message))
    return app


def main() -> None:
    config.validate()
    logger.info("Starting Purwa bot dengan model %s...", config.CLAUDE_MODEL)
    app = build_app()
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
