import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

BOT_TOKEN = os.getenv("8937535669:AAFbE4Zfgjz4rD1nCTAvqOrFmETvetie81U")

async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    for member in update.message.new_chat_members:
        if member.username:
            await update.message.reply_text(
                f"@{member.username} ikut gb mana lek??"
            )
        else:
            await update.message.reply_text(
                f"{member.full_name} ikut gb mana lek??"
            )

app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(
    MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome)
)

print("Bot berjalan...")
app.run_polling()
