import os
import requests
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
)

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
API_KEY = os.getenv("FOOTBALL_API_KEY")

API_URL = "https://api.footballdata.io/v1/fixtures"

headers = {
    "Authorization": f"Bearer {API_KEY}"
}


async def today(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        response = requests.get(API_URL, headers=headers)
        data = response.json()

        if not data.get("data"):
            await update.message.reply_text("আজ কোনো ম্যাচ পাওয়া যায়নি।")
            return

        text = "🏆 আজকের ম্যাচসমূহ:\n\n"

        for match in data["data"][:10]:
            home = match.get("home_team", "Unknown")
            away = match.get("away_team", "Unknown")
            status = match.get("status", "")
            text += f"{home} vs {away}\nস্ট্যাটাস: {status}\n\n"

        await update.message.reply_text(text)

    except Exception as e:
        await update.message.reply_text(str(e))


app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("today", today))

app.run_polling()