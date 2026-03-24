import os
import django

# Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'main.settings')
django.setup()

from users.models import User
import telebot

TOKEN = "7836416133:AAFMS7gV9emkaWHHmaL7Gl4nx2AkQiz3fGk"  # BotFather dan olgan token
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start_handler(message):
    # Foydalanuvchi ma'lumotlarini olish
    tg_id = message.from_user.id
    username = message.from_user.username or "Noma'lum"
    full_name = f"{message.from_user.first_name} {message.from_user.last_name or ''}".strip()

    # Database ga yozish yoki yangilash
    user, created = User.objects.get_or_create(
        telegram_id=tg_id,
        defaults={'username': username, 'full_name': full_name}
    )
    if not created:
        user.username = username
        user.full_name = full_name
        user.save()

    # Database dan qayta olish
    db_user = User.objects.get(telegram_id=tg_id)

    # Foydalanuvchiga yuborish (aniq formatda)
    text = (
        "Siz muvaffaqiyatli ro‘yxatdan o‘tdingiz!\n\n"
        f"ID: {db_user.telegram_id}\n"
        f"Ism: {db_user.full_name}\n"
        f"Username: @{db_user.username}"
    )

    bot.send_message(message.chat.id, text)

bot.polling()