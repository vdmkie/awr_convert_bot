import telebot
import os
from telebot import types

# Получение токена из переменных окружения
API_TOKEN = os.getenv('BOT_TOKEN')

if not API_TOKEN:
    raise ValueError("Токен бота не найден. Проверьте переменные окружения.")

bot = telebot.TeleBot(API_TOKEN)

# База данных разрешенных номеров
ALLOWED_NUMBERS = [
    '+380937149280',
]

ACCESS_LINK = 'https://t.me/assistant_telecom'

@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    btn_contact = types.KeyboardButton(text="Поделиться номером", request_contact=True)
    markup.add(btn_contact)
    bot.send_message(
        message.chat.id, 
        "Здравствуйте. Для получения доступа необходимо подтвердить Ваш номер телефона.", 
        reply_markup=markup
    )

@bot.message_handler(content_types=['contact'])
def handle_contact(message):
    phone_number = message.contact.phone_number
    if phone_number in ALLOWED_NUMBERS:
        response_text = f"Доступ разрешен. Ваша ссылка: {ACCESS_LINK}"
        bot.send_message(message.chat.id, response_text)
    else:
        response_text = "в доступе отказано - обратитесь к AWR"
        bot.send_message(message.chat.id, response_text)
    markup = types.ReplyKeyboardRemove()
    bot.send_message(message.chat.id, "Запрос завершен.", reply_markup=markup)

if __name__ == '__main__':
    print("Бот запущен...")
    bot.infinity_polling(timeout=60, long_polling_timeout=60)