from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
import openai

# 🔑 BURAYA KENDİ ANAHTARLARINIZI KOYUN
TELEGRAM_BOT_TOKEN = "8255578560:AAHoL2GWccmtkFyhMEIAufdhEpSfDa3NlYA"
OPENAI_API_KEY = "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"

openai.api_key = OPENAI_API_KEY


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    name = update.message.text.strip()

    prompt = f"""
    '{name}' ismini temel alan kısa, duygusal ve akıcı bir hikâye yaz.
    Hikâye doğal olsun, sanki bir insan anlatıyormuş gibi.
    """

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        story = response.choices[0].message.content.strip()
        await update.message.reply_text(story)

    except Exception as e:
        await update.message.reply_text("Bir an duraksadım… tekrar yazar mısın?")


def main():
    app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("Bot çalışıyor...")
    app.run_polling()


if __name__ == "__main__":
    main()
