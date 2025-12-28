from config import token
from main import Car

import telebot
import random
import os


bot = telebot.TeleBot(token)


# Handle '/start' and '/help'
@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, """\
Привет, я бот.\
""")

@bot.message_handler(commands=['car'])
def ceate_car(message):
    car = Car()
    bot.reply_to(message, "Вы создали автомобиль" + car.info())


# Handle all other messages with content_type 'text' (content_types defaults to ['text'])
@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.reply_to(message, message.text)

@bot.message_handler(commands=['mem'])
def send_mem(message):
    file_list = os.listdir("mems")
    img_name = random.choice(file_list)
    with open(f'mems/{img_name}', 'rb') as f:
        bot.send_photo(message.chat.id, f)


bot.infinity_polling()