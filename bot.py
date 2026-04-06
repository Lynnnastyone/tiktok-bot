import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import yt_dlp

BOT_TOKEN = "8609034470:AAEp6gIlFCJPj40alUWIdIOKtCAsokSk3TM"

async def download_tiktok(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text

    if "tiktok.com" not in url:
        await update.message.reply_text("Send TikTok link!")
        return

    ydl_opts = {
        'outtmpl': 'video.%(ext)s',
        'format': 'mp4',
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        await update.message.reply_video(video=open("video.mp4", "rb"))

        os.remove("video.mp4")

    except Exception as e:
        await update.message.reply_text("Error: " + str(e))


app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT, download_tiktok))

app.run_polling()
