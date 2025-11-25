# file: translator_bot.py
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
from deep_translator import GoogleTranslator

# Foydalanuvchi til holati (user_id -> target_lang)
user_lang = {}

# Qabul qilinadigan til kodlari misollari:
SUPPORTED = {
    "uz": "Uzbek", "ru": "Russian", "en": "English", "de": "German", "tr": "Turkish",
    "fr": "French", "es": "Spanish", "ar": "Arabic"
}

def translate_text(text: str, target: str) -> str:
    try:
        return GoogleTranslator(source="auto", target=target).translate(text)
    except Exception as e:
        return f"Tarjima xatosi: {e}"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = (
        "Assalomu alaykum! Men tarjimon botman.\n"
        "Tilni tanlash: /lang <kod>\n"
        f"Masalan: /lang uz yoki /lang en\n"
        f"Qo‘llab-quvvatlanadigan tillar: {', '.join([f'{k}({v})' for k,v in SUPPORTED.items()])}"
    )
    await update.message.reply_text(msg)

async def set_lang(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Til kodini kiriting. Masalan: /lang en")
        return

    lang = context.args[0].lower()
    if lang not in SUPPORTED:
        await update.message.reply_text(
            f"Noto‘g‘ri kod. Mavjud: {', '.join(SUPPORTED.keys())}"
        )
        return

    user_id = update.effective_user.id
    user_lang[user_id] = lang
    await update.message.reply_text(f"Tarjima tili o‘rnatildi: {lang} ({SUPPORTED[lang]})")

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    target = user_lang.get(user_id, "uz")  # Default: uz
    text = update.message.text.strip()
    translated = translate_text(text, target)
    await update.message.reply_text(translated)

def main():
    # TOKENNI O‘RNINGIZGA QO‘YING
    TOKEN = "8429550516:AAEIFhOWhkrw3kzOM7b3uR8Nn0PmGMLWYjo"
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("lang", set_lang))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    print("Bot ishga tushdi. Ctrl+C bilan to‘xtatish mumkin.")
    app.run_polling()

if __name__ == "__main__":
    main()





