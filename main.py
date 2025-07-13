import os
import time
import feedparser
import telebot
import threading
import urllib.parse
from dotenv import load_dotenv
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

load_dotenv()

bot = telebot.TeleBot(os.getenv("API_TOKEN"))
def start_key():
    keyboard = InlineKeyboardMarkup()
    keyboard.row(
        InlineKeyboardButton("❗ Notify me about", callback_data=f"_about"),
    )
    keyboard.row(
        InlineKeyboardButton("❓ How to use", callback_data="howtouse")
    )
    
    return keyboard

def _how_to_use():
    pass

def build_keyboard(keyword):
    keyboard = InlineKeyboardMarkup()
    keyboard.row(
        InlineKeyboardButton("📨 Show Top 3", callback_data=f"top3_{keyword}"),
        InlineKeyboardButton("🔁 Change Keyword", callback_data="change")
    )
    keyboard.row(
        InlineKeyboardButton("🛑 Stop Tracking", callback_data="stop")
    )
    return keyboard

@bot.message_handler(commands=['start', 'help'])
def start(message):
    bot.send_message(message.chat.id,"Hi This is News notifier bot",parse_mode="Markdown", reply_markup=start_key())

@bot.callback_query_handler(func=lambda call: True)
def handle_message(call):
    __call_id = call.message.chat.id

    if call.data.startswith("howtouse"):
        bot.send_message(__call_id, "This is how to use the bot.", parse_mode="Markdown", reply_markup=start_key())
        bot.answer_callback_query(call.id)


bot.polling()