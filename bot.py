from config import TOKEN
from downloader import get_video_info
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)
 

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Welcome to MediaMint Bot!\n\n"
        "📥 Mujhe YouTube, Instagram ya X ka public link bhejiye."
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if "youtube.com" in text or "youtu.be" in text:
        try:
            # Processing message
            await update.message.reply_text("⏳ Fetching video information...")

            # Video info
            info = get_video_info(text)

            # Result
            await update.message.reply_text(
                f"✅ Video Found\n\n"
                f"🎬 Title: {info['title']}\n"
                f"👤 Channel: {info['uploader']}\n"
                f"⏱ Duration: {info['duration']} sec\n"
                f"👀 Views: {info['view_count']}"
            )

        except Exception as e:
            print(e)
            await update.message.reply_text("❌ Video fetch nahi ho payi.")

    elif "instagram.com" in text:
        await update.message.reply_text("📸 Instagram link detect ho gaya.")

    elif "x.com" in text or "twitter.com" in text:
        await update.message.reply_text("🐦 X (Twitter) link detect ho gaya.")

    else:
        await update.message.reply_text(
            "❌ Ye supported link nahi hai.\n\n"
            "YouTube, Instagram ya X ka public link bhejiye."
        )


app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

print("✅ MediaMint Bot is running...")

app.run_polling()