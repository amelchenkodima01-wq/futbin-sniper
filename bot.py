
import os
import logging
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⚽ FC 27 TRACKER\n\n"
        "Привет! Бот работает.\n\n"
        "Команды:\n"
        "/start — главное меню\n"
        "/status — состояние бота\n"
        "/help — помощь"
    )


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📊 FC 27 TRACKER\n\n"
        "🟢 Telegram: подключён\n"
        "🟢 GitHub Actions: настроен\n"
        "🟡 Исторические данные: пока не подключены"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "ℹ️ Помощь\n\n"
        "Бот предназначен для просмотра информации "
        "и исторических данных FC 27."
    )


def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN не найден!")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CommandHandler("help", help_command))

    async def run_once():
        async with app:
            await app.start()
            await app.updater.start_polling()
            await app.updater.stop()
            await app.stop()

    import asyncio
    asyncio.run(run_once())


if __name__ == "__main__":
    main()
  
