from telegram.ext import ApplicationBuilder, CommandHandler
import sqlite3

TOKEN = "SEU_TOKEN"

conn = sqlite3.connect("database.db", check_same_thread=False)
cursor = conn.cursor()

def tipo_user(tg):
    cursor.execute("SELECT tipo FROM users WHERE telegram_id=?", (str(tg),))
    r = cursor.fetchone()
    return r[0] if r else None

async def start(update, context):
    await update.message.reply_text("🤖 Bot Free Fire")

async def menu(update, context):
    await update.message.reply_text(
        "/criarsala\n/enviarsala\n/listasala\n/status"
    )

async def criarsala(update, context):
    if tipo_user(update.effective_user.id) != "adm":
        await update.message.reply_text("Sem permissão")
        return
    await update.message.reply_text("Crie pelo site")

async def status(update, context):
    cursor.execute("SELECT COUNT(*) FROM salas")
    total = cursor.fetchone()[0]
    await update.message.reply_text(f"Salas cadastradas: {total}")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("menu", menu))
app.add_handler(CommandHandler("criarsala", criarsala))
app.add_handler(CommandHandler("status", status))
app.run_polling()
