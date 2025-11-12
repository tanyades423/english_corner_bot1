# main.py
import logging
from telegram.ext import (
    ApplicationBuilder, CommandHandler, MessageHandler, filters,
    CallbackQueryHandler, PreCheckoutQueryHandler
)
from config import BOT_TOKEN, DEBUG
from handlers import (
    start_handler, text_handler, callback_query_handler,
    precheckout_handler, successful_payment_handler, give_access_command
)
from db import init_db

logging.basicConfig(level=logging.DEBUG if DEBUG else logging.INFO)
logger = logging.getLogger(__name__)

def main():
    init_db()
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start_handler))
    app.add_handler(CommandHandler("give_access", give_access_command))  # /give_access <user_id> <course_id>

    app.add_handler(CallbackQueryHandler(callback_query_handler))

    # Payments
    app.add_handler(PreCheckoutQueryHandler(precheckout_handler))
    app.add_handler(MessageHandler(filters.SUCCESSFUL_PAYMENT, successful_payment_handler))

    # Текстовые сообщения (меню и ответы на тест)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, text_handler))

    logger.info("Bot starting...")
    app.run_polling()

if __name__ == "__main__":
    main()
