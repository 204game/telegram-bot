from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# ⚠️ ВСТАВЬ СЮДА НОВЫЙ ТОКЕН (пересоздай в @BotFather)
BOT_TOKEN = "8248881933:AAHFfGzfs-r6k4Mn8E9zQTslg2YK_y1qfG8"
OWNER_ID = 5710949496  # твой Telegram ID (узнай у @userinfobot)

# Хранилище временных данных пользователей
user_data = {}

# --- Команда /start ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    user_data[user.id] = {"step": 1}

    await update.message.reply_text("📞 Telefon raqamingizni kiriting:")

# --- Обработка сообщений ---
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    text = update.message.text.strip()

    # Если пользователь не начинал, отправим /start
    if user.id not in user_data:
        await update.message.reply_text("Boshlash uchun /start ni bosing 🙂")
        return

    step = user_data[user.id]["step"]

    # 1-qadam: Telefon raqami
    if step == 1:
        user_data[user.id]["phone"] = text
        user_data[user.id]["step"] = 2
        await update.message.reply_text("👤 Ism familiyangizni kiriting:")
        return

    # 2-qadam: Ism familiya
    if step == 2:
        user_data[user.id]["name"] = text
        user_data[user.id]["step"] = 3
        await update.message.reply_text("🎂 Tug‘ilgan yilingizni kiriting:")
        return

    # 3-qadam: Tug‘ilgan yil
    if step == 3:
        user_data[user.id]["birth_year"] = text

        # Отправляем владельцу все данные
        msg = (
            f"📩 Yangi foydalanuvchi ma'lumot yubordi:\n\n"
            f"📞 Telefon: {user_data[user.id]['phone']}\n"
            f"👤 Ism Familiya: {user_data[user.id]['name']}\n"
            f"🎂 Tug‘ilgan yil: {user_data[user.id]['birth_year']}\n"
            f"🆔 Telegram: @{user.username or user.first_name}"
        )
        await context.bot.send_message(chat_id=OWNER_ID, text=msg)

        await update.message.reply_text("✅ Ma'lumot yuborildi! Rahmat!")
        del user_data[user.id]  # Очистить данные после отправки

# --- Основной запуск ---
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Bot ishlayapti ✅")
    app.run_polling()

if __name__ == "__main__":
    main()
