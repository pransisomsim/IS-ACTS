import os
import time
import feedparser
import telebot
import threading
import urllib.parse
from dotenv import load_dotenv
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

class NewsFetcher:
    def __init__(self):
        self.__last_sent_titles = {}
    
    def escape_markdown(self, text):
        escape_chars = r'\_*[]()~`>#+-=|{}.!'
        return ''.join(f'\\{c}' if c in escape_chars else c for c in text)
    
    def fetch_latest_news(self, __chat_id, keyword):
        encoded = urllib.parse.quote(keyword)
        url = f"https://news.google.com/rss/search?q={encoded}"
        feed = feedparser.parse(url)

        if not feed.entries:
            print("No entries found.")
            return

        if __chat_id not in self.__last_sent_titles:
            self.__last_sent_titles[__chat_id] = set()

        new_articles = []
        for entry in feed.entries:
            title = entry.title
            link = entry.link
            published_raw = entry.get("published_parsed")

            published = time.strftime("%b %d, %Y %I:%M %p", published_raw) if published_raw else "No date"

            if title not in self.__last_sent_titles[__chat_id]:
                new_articles.append((title, link, published))
                self.__last_sent_titles[__chat_id].add(title)
                
        return new_articles
        # for title, link, published in reversed(new_articles):
        #     print(f"📰 {keyword} ({published})\n• {title} ({link})")
        #     msg = f"📰 *{self.escape_markdown(keyword)}*\n• [{self.escape_markdown(title)}]({self.escape_markdown(link)})"
        #     time.sleep(3)

class TelegramNews:
    def __init__(self):
        load_dotenv()
        self.__bot = telebot.TeleBot(os.getenv("API_TOKEN"))
        self.__fetcher = NewsFetcher()
        self.__waiting_for = set()
        self.__user_input = {}
        self.set_handlers()

        
    def set_handlers(self):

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
            return """
                ✏️ Send your new keyword using:\n`/news your_topic`
            """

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

        @self.__bot.message_handler(commands=['start', 'help'])
        def start(message):
            self.__bot.send_message(
                message.chat.id,
                "Hi This is News notifier bot",
                parse_mode="Markdown",
                reply_markup=start_key()
            )

        @self.__bot.callback_query_handler(func=lambda call: True)
        def handle_message(call):
            __call_id = call.message.chat.id

            if call.data.startswith("howtouse"):
                self.__bot.send_message(
                    __call_id,
                    _how_to_use(),
                    parse_mode="Markdown",
                    reply_markup=start_key()
                )
                self.__bot.answer_callback_query(call.id)

            elif call.data.startswith("_about"):
                __chat_id = call.message.chat.id
                self.__waiting_for.add(__chat_id)
                self.__bot.send_message(__chat_id, "✏️ What topic do you want to be notified about?")
                self.__bot.answer_callback_query(call.id)

        @self.__bot.message_handler(func=lambda message: message.chat.id in self.__waiting_for)
        def handle_keyword_input(message):
            keyword = message.text.strip()
            chat_id = message.chat.id

            if keyword:
                self.__user_input[chat_id] = keyword
                self.__waiting_for.discard(chat_id)
                self.__bot.send_message(
                    chat_id,
                    f"🔔 You'll now be notified about: *{keyword}*",
                    parse_mode="Markdown"
                )
            else:
                self.__bot.send_message(chat_id, "❌ Please enter a valid topic.")

    def run(self):
        self.__bot.polling()

if __name__ == "__main__":
    bot = TelegramNews()
    bot.run()