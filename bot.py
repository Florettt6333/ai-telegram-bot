import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, filters, ContextTypes
from groq import Groq


TELEGRAM_TOKEN = "ВАШ_TELEGRAM_TOKEN"
GROQ_API_KEY = "ВАШ_GROQ_API_KEY"

groq_client = Groq(api_key=GROQ_API_KEY)

SYSTEM_PROMPT = """Ты умный бизнес-ассистент. 
Отвечаешь чётко, по делу, без лишней воды. 
Помогаешь с анализом, задачами, вопросами по бизнесу и технологиям."""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Я AI-ассистент на базе LLM.\nЗадай любой вопрос 👇"
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text

    await update.message.reply_text("Думаю...")

    response = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_text}
        ]
    )

    answer = response.choices[0].message.content
    await update.message.reply_text(answer)

if __name__ == "__main__":
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("Бот запущен...")
    app.run_polling()
