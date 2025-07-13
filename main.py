import os
import time
import threading
import feedparser
import urllib.parse
import telebot
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

class NewsFetcher:
    def __init__(self):
        self.__last_sent_titles = {}

    def escape_markdown(self, text):
        escape_chars = r'\_*[]()~`>#+-=|{}.!'
        return ''.join(f'\\{c}' if c in escape_chars else c for c in text)

    def fetch_latest_news(self, chat_id, keyword):
        encoded = urllib.parse.quote(keyword)
        url = f"https://news.google.com/rss/search?q={encoded}"
        feed = feedparser.parse(url)

        if not feed.entries:
            return []

        if chat_id not in self.__last_sent_titles:
            self.__last_sent_titles[chat_id] = set()

        new_articles = []
        for entry in feed.entries:
            title = entry.title
            link = entry.link
            published_raw = entry.get("published_parsed")

            published = time.strftime("%b %d, %Y %I:%M %p", published_raw) if published_raw else "No date"

            if title not in self.__last_sent_titles[chat_id]:
                new_articles.append((title, link, published))
                self.__last_sent_titles[chat_id].add(title)

        return new_articles

class TelegramNews:
    def __init__(self):
        load_dotenv()
        self.__bot = telebot.TeleBot(os.getenv("API_TOKEN"))
        self.__fetcher = NewsFetcher()
        self.__waiting_for = set()
        self.__user_keywords = {}
        self.set_handlers()

        threading.Thread(target=self.__background_news_loop, daemon=True).start()

    def set_handlers(self):
        def start_keyboard():
            keyboard = InlineKeyboardMarkup()
            keyboard.row(InlineKeyboardButton("❗ Notify me about", callback_data="_about"))
            keyboard.row(InlineKeyboardButton("❓ How to use", callback_data="howtouse"))
            return keyboard

        def how_to_use():
            return "✏️ Send your new keyword using:\n`/news your_topic`"

        @self.__bot.message_handler(commands=['start', 'help'])
        def start(message):
            self.__bot.send_message(
                message.chat.id,
                "👋 Welcome! I'm a news bot.\nChoose an option:",
                parse_mode="Markdown",
                reply_markup=start_keyboard()
            )

        @self.__bot.callback_query_handler(func=lambda call: True)
        def handle_callback(call):
            chat_id = call.message.chat.id
            data = call.data

            if data == "howtouse":
                self.__bot.send_message(chat_id, how_to_use(), parse_mode="Markdown", reply_markup=start_keyboard())
            elif data == "_about":
                self.__waiting_for.add(chat_id)
                self.__bot.send_message(chat_id, "✏️ What topic do you want to be notified about?")
            self.__bot.answer_callback_query(call.id)

        @self.__bot.message_handler(func=lambda message: message.chat.id in self.__waiting_for)
        def handle_keyword(message):
            keyword = message.text.strip()
            chat_id = message.chat.id

            if keyword:
                self.__user_keywords[chat_id] = keyword
                self.__waiting_for.discard(chat_id)
                self.__bot.send_message(
                    chat_id,
                    f"🔔 You'll now be notified about: *{keyword}*",
                    parse_mode="Markdown"
                )
            else:
                self.__bot.send_message(chat_id, "❌ Please enter a valid topic.")

    def __background_news_loop(self):
        while True:
            for chat_id, keyword in self.__user_keywords.items():
                articles = self.__fetcher.fetch_latest_news(chat_id, keyword)
                for title, link, published in articles:
                    try:
                        display_title = title.split(" - ")[0]

                        msg = (
                            f"📰 *{self.__fetcher.escape_markdown(keyword.upper())}* \\({self.__fetcher.escape_markdown(published)}\\)\n"
                            f"• [{self.__fetcher.escape_markdown(display_title)}]({self.__fetcher.escape_markdown(link)})\n"
                        )

                        self.__bot.send_message(chat_id, msg, parse_mode="MarkdownV2")
                        time.sleep(10)
                    except Exception as e:
                        print(f"⚠️ Error sending to {chat_id}: {e}")                

            time.sleep(1)

    def run(self):
        self.__bot.polling()

if __name__ == "__main__":
    TelegramNews().run()
