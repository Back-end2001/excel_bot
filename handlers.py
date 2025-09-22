from telegram import Update
from telegram.ext import ContextTypes
from excel_utils import save_to_excel
from ocr_utils import image_to_text
from keyboards import main_menu
import os

EXCEL_FILE_MAIN = "output.xlsx"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Salom! Quyidagi menyudan tanlang 👇",
        reply_markup=main_menu()
    )



async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    if not text:
        await update.message.reply_text("❌ Matn bo'sh.")
        return

    data = {}
    for line in text.split("\n"):
        if ":" in line:
            key, value = line.split(":", 1)
            data[key.strip()] = value.strip()

    file_path = save_to_excel(data)

    with open(file_path, "rb") as f:
        await update.message.reply_document(f, filename=os.path.basename(file_path))

async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    photo = update.message.photo[-1]
    file = await photo.get_file()
    file_path = "input.jpg"
    await file.download_to_drive(file_path)

    text = image_to_text(file_path)
    await update.message.reply_text(f"📄 Rasmda aniqlangan matn:\n{text}")

    data = {}
    for line in text.split("\n"):
        if ":" in line:
            key, value = line.split(":", 1)
            data[key.strip()] = value.strip()

    if data:
        file_path = save_to_excel(data)
        with open(file_path, "rb") as f:
            await update.message.reply_document(f, filename=os.path.basename(file_path))
    else:
        await update.message.reply_text("❌ Rasmda kerakli formatdagi ma'lumot topilmadi.")

async def menu_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "send_text":
        sample_text = """
👇 Iltimos, quyidagi formatda ma'lumotlarni yuboring:

Texnika nomi: Invertor
Egasi F.I.O.: Abdubois Xolmatov
Aybi yoki texnik xolati: Kuygan, katta kuchlanish ta'sirida
Telefon raqami: +998931667630
Qabul qiluvchi: Abdubois
Bajaruvchi: Javlonbek
Qabul qilingan vaqti: 16.08.2025
Topshirilgan vaqti: 23.09.2025
Ta'mirlangan qismi: Carter
To'lov turi: Payme
Xarajat: 40 000 so'm
        """
        await query.message.reply_text(sample_text)

    elif query.data == "send_photo":
        await query.message.reply_text("📸 Iltimos, rasm yuboring.")

    elif query.data == "download_report":
        if os.path.exists(EXCEL_FILE_MAIN):
            with open(EXCEL_FILE_MAIN, "rb") as f:
                await query.message.reply_document(f, filename=EXCEL_FILE_MAIN)
        else:
            await query.message.reply_text("❌ Hozircha hisobot yo‘q.")


