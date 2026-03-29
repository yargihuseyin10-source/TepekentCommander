import os, asyncio, threading
from telegram.ext import Application, MessageHandler, filters
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("TELEGRAM_TOKEN")

class BotManager:
    def __init__(self, ui_callback):
        self.ui_callback = ui_callback
        self.app = Application.builder().token(TOKEN).connect_timeout(30).build()

    def start(self):
        self.app.add_handler(MessageHandler(filters.ALL, self.handle_msg))
        self.app.run_polling(stop_signals=None)

    async def handle_msg(self, update, context):
        msg = update.message.text
        # Arayüze (GUI) haber ver
        self.ui_callback(f"TG:{update.effective_user.first_name}", msg)
