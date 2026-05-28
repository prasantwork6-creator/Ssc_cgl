import os
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters

# Group ya Bio ki link yahan likho
PROMO_TEXT = "Join my group: https://t.me/your_link_here"

async def start(update, context):
    await update.message.reply_text('Bot Active! Quiz shuru karne ke liye /quiz likhein.')

async def quiz(update, context):
    # Yahan tumhara quiz logic aayega
    await update.message.reply_text('Quiz khatam! Yeh raha Leaderboard: [User1: 10, User2: 8]')
    await update.message.reply_text(PROMO_TEXT)

if __name__ == '__main__':
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    app = ApplicationBuilder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("quiz", quiz))
    app.run_polling()
    
