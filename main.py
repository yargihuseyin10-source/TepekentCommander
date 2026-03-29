import sys, os
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QTextEdit, QLineEdit
from core.bot_logic import BotManager
import threading

class TepekentUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TEPEKENT COMMANDER - STEALTH")
        self.resize(900, 600)
        self.setStyleSheet("background:#0D0D0D; color:#E0E0E0; font-family:Consolas;")
        
        layout = QVBoxLayout(self)
        self.log = QTextEdit(); self.log.setReadOnly(True)
        self.log.setStyleSheet("background:#151515; border:1px solid #333; border-radius:10px;")
        layout.addWidget(self.log)
        
        self.input = QLineEdit(); self.input.setPlaceholderText("Komut...")
        layout.addWidget(self.input)

        # Botu Başlat
        self.bot = BotManager(self.update_log)
        threading.Thread(target=self.bot.start, daemon=True).start()

    def update_log(self, sender, text):
        self.log.append(f"<b>[{sender}]:</b> {text}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TepekentUI()
    window.show()
    sys.exit(app.exec())
