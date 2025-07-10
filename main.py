import os
import requests
import telebot
from dotenv import load_dotenv

load_dotenv()
bot = telebot.TeleBot(os.getenv("API_TOKEN"))

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Hello this bot is working")

bot.polling()