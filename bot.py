
import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

TOKEN = os.environ.get("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Валера на связи! 🤝\n\n"
        "Я подключён и готов к настройке.\n"
        "Команда /ping проверяет связь."
    )

async def ping(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("На связи! Валера работает. 🔥")

async def channel_post(update: Update, context: ContextTypes.DEFAULT_TYPE):
    post = update.channel_post
    if post:
        logging.info(
            "Новая публикация в канале %s: %s",
            post.chat.title,
            post.text or "[медиа или публикация без текста]"
        )

async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE):
    logging.exception("Ошибка при обработке обновления:", exc_info=context.error)

def main():
    if not TOKEN:
        raise RuntimeError("Не задан BOT_TOKEN в настройках Render")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("ping", ping))
    app.add_handler(
        MessageHandler(filters.ChatType.CHANNEL, channel_post)
    )
    app.add_error_handler(error_handler)

    logging.info("Валера запускается...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
