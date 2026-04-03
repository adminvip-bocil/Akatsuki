from pyrogram import Client, filters
import base64

# --- ISI DATA KAMU DI SINI ---
API_ID = 1234567 
API_HASH = "isi_api_hash_kamu"
BOT_TOKEN = "isi_token_botfather_kamu"

app = Client("my_file_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

@app.on_message(filters.document | filters.video | filters.audio | filters.photo)
async def get_file(client, message):
    file_id = None
    if message.document: file_id = message.document.file_id
    elif message.video: file_id = message.video.file_id
    elif message.photo: file_id = message.photo.file_id
    
    if file_id:
        encoded_id = base64.urlsafe_b64encode(file_id.encode()).decode().rstrip("=")
        bot_info = await client.get_me()
        share_link = f"https://t.me/{bot_info.username}?start={encoded_id}"
        await message.reply_text(f"✅ **File Berhasil!**\n\nLink Share:\n`{share_link}`")

@app.on_message(filters.command("start") & filters.private)
async def send_file(client, message):
    if len(message.command) > 1:
        try:
            code = message.command[1]
            file_id = base64.urlsafe_b64decode(code + "===").decode()
            await client.send_cached_media(chat_id=message.chat.id, file_id=file_id)
        except:
            await message.reply_text("❌ Link salah.")
    else:
        await message.reply_text("Kirim file ke saya untuk dapat link!")

app.run()
