import os
import telebot
from telebot import types

TOKEN = os.environ['TELEGRAM_BOT_TOKEN']
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add("✂️ Записаться")
    bot.send_message(message.chat.id,
                     "Привет! Я бот для записи в парикмахерскую 💈",
                     reply_markup=kb)

@bot.message_handler(func=lambda m: m.text == "✂️ Записаться")
def choose_service(message):
    kb = types.InlineKeyboardMarkup()
    kb.add(
        types.InlineKeyboardButton("Мужская стрижка", callback_data="male"),
        types.InlineKeyboardButton("Женская стрижка", callback_data="female"),
        types.InlineKeyboardButton("Борода", callback_data="beard")
    )
    bot.send_message(message.chat.id, "Выберите услугу:", reply_markup=kb)

@bot.callback_query_handler(func=lambda c: True)
def callback(call):
    if call.data in ["male", "female", "beard"]:
        kb = types.InlineKeyboardMarkup()
        kb.add(
            types.InlineKeyboardButton("Сегодня", callback_data="today"),
            types.InlineKeyboardButton("Завтра", callback_data="tomorrow")
        )
        bot.edit_message_text("Выберите дату:", call.message.chat.id, call.message.message_id, reply_markup=kb)
    elif call.data in ["today", "tomorrow"]:
        bot.edit_message_text("✅ Вы записаны!\nАдминистратор свяжется с вами 💈",
                              call.message.chat.id, call.message.message_id)

bot.infinity_polling()
