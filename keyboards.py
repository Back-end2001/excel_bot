from telegram import InlineKeyboardMarkup, InlineKeyboardButton

def main_menu():
    buttons = [
        [InlineKeyboardButton("📑 Matn yuborish", callback_data="send_text")],
        [InlineKeyboardButton("🖼 Rasm yuborish", callback_data="send_photo")],
        [InlineKeyboardButton("📊 Hisobotni yuklab olish", callback_data="download_report")]
    ]
    return InlineKeyboardMarkup(buttons)
