import re
import os
import time
import threading
import feedparser
import urllib.parse
import telebot
from dotenv import load_dotenv
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from datetime import datetime, timezone, timedelta

class NewsFetcher:
    def __init__(self):
        self.__last_sent_titles = {}
    
    def is_valid_keyword(self, keyword):
        return bool(re.fullmatch(r"[A-Za-z\s\-]{3,}", keyword))
    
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

            if published_raw:
                utc_dt = datetime.fromtimestamp(time.mktime(published_raw), tz=timezone.utc)
                pht_dt = utc_dt.astimezone(timezone(timedelta(hours=8)))
                published = pht_dt.strftime("%b %d, %Y %I:%M %p") + " PHT"
            else:
                published = "No date"

            thumbnail = None
            if "media_thumbnail" in entry:
                thumbnail = entry.media_thumbnail[0]['url']
            elif "media_content" in entry:
                thumbnail = entry.media_content[0]['url']
            else:
                for l in entry.get("links", []):
                    if "image" in l.get("type", ""):
                        thumbnail = l.get("href")
                        break

            if title not in self.__last_sent_titles[chat_id]:
                new_articles.append((title, link, published, thumbnail))
                self.__last_sent_titles[chat_id].add(title)

        return new_articles

class TelegramNews:
    def __init__(self):
        load_dotenv()
        self.__bot = telebot.TeleBot(os.getenv("API_TOKEN"))
        self.__fetcher = NewsFetcher()
        self.__waiting_for = set()
        self.__user_keywords = {}
        self.__auto_users = set()
        self.__blocked_topics = set()
        self.__default_keyword = "Breaking News"

        self.__user_delays = {}
        self.__delay = 5

        self.set_handlers()
        threading.Thread(target=self.__background_news_loop, daemon=True).start()

    def set_handlers(self):
        def start_keyboard():
            keyboard = InlineKeyboardMarkup()
            keyboard.row(
                InlineKeyboardButton("✅ Auto News", callback_data="_auto"),
                InlineKeyboardButton("🛎️ Notify me about", callback_data="_about"),
            )
            keyboard.row(
                InlineKeyboardButton("❓ How to use", callback_data="howtouse")
            )
            return keyboard
        
        def how_to_use():
            return (
                "🧠 *How to Use This Bot:*\n\n"
                "1. Just _/start_ then choose what topic to notify.\n"
                "2. If you send a new topic, it will *replace* the previous one.\n"
                "3. _/delay <seconds>_ for notification delay.\n"
                "4. _/stop_ to stop the notification.\n"
                "5. The bot will automatically track that topic and send news from news.google.com when available.\n\n"
                "_There are no special commands—just type your topic and let the bot do the rest!_"
            )

        @self.__bot.message_handler(commands=['start', 'help'])
        def start(message):
            chat_id = message.chat.id

            self.__blocked_topics.discard(chat_id)
            self.__user_keywords.pop(chat_id, None)
            self.__auto_users.discard(chat_id)
            self.__waiting_for.discard(chat_id)
            self.__user_delays.pop(chat_id, None)
            self.__fetcher._NewsFetcher__last_sent_titles.pop(chat_id, None)

            self.__bot.send_message(
                chat_id,
                "👋 Welcome! I'm a news bot.\nChoose an option:",
                parse_mode="Markdown",
                reply_markup=start_keyboard()
            )

        @self.__bot.message_handler(commands=['stop'])
        def stop_notifications(message):
            chat_id = message.chat.id
            self.__blocked_topics.add(chat_id)
            self.__user_keywords.pop(chat_id, None)
            self.__auto_users.discard(chat_id)
            self.__waiting_for.discard(chat_id)
            self.__user_delays.pop(chat_id, None)
            self.__fetcher._NewsFetcher__last_sent_titles.pop(chat_id, None)

            self.__bot.send_message(
                chat_id,
                "❌ Notifications have been stopped for all topics.\nUse /start to begin again."
            )


        @self.__bot.message_handler(commands=['delay'])
        def set_delay(message):
            chat_id = message.chat.id
            try:
                parts = message.text.split()
                if len(parts) == 2 and parts[1].isdigit():
                    delay = int(parts[1])
                    self.__user_delays[chat_id] = max(1, delay)
                    self.__bot.send_message(chat_id, f"⏱️ Notification delay set to {delay} seconds.")
                else:
                    self.__bot.send_message(chat_id, "Usage: /delay <seconds>")
            except:
                self.__bot.send_message(chat_id, "Error setting delay.")

        @self.__bot.callback_query_handler(func=lambda call: True)
        def handle_callback(call):
            chat_id = call.message.chat.id
            data = call.data

            if chat_id in self.__blocked_topics:
                self.__bot.send_message(chat_id, "❌ Notifications are currently stopped. Use /start to resume.")
                self.__bot.answer_callback_query(call.id)
                return

            if data == "howtouse":
                self.__bot.send_message(chat_id, how_to_use(), parse_mode="Markdown", reply_markup=start_keyboard())
            elif data == "_about":
                self.__waiting_for.add(chat_id)
                self.__bot.send_message(chat_id, "✏️ What topic do you want to be notified about?")
            elif data == "_auto":
                self.__auto_users.add(chat_id)
                self.__bot.send_message(chat_id, f"✅ You will be automatically notified about: *{self.__default_keyword}*", parse_mode="Markdown")

            self.__bot.answer_callback_query(call.id)

        @self.__bot.message_handler(func=lambda message: message.chat.id not in self.__blocked_topics and not message.text.strip().startswith('/'))
        def handle_keyword(message):
            keyword = message.text.strip()
            chat_id = message.chat.id

            if chat_id not in self.__waiting_for:
                self.__bot.send_message(
                    chat_id,
                    "ℹ️ Please press *'Notify me about'* before typing a topic.",
                    parse_mode="Markdown"
                )
                return

            if keyword.lower() in {'start', 'stop', 'delay', 'help'}:
                self.__bot.send_message(chat_id, "❌ That looks like a command. Please enter a different topic.")
                return

            if not self.__fetcher.is_valid_keyword(keyword):
                self.__bot.send_message(
                    chat_id,
                    "❌ Invalid topic. Please use only letters, spaces, or hyphens. Example: `taal`, `earthquake`, `rain`.",
                    parse_mode="Markdown"
                )
                return

            articles = self.__fetcher.fetch_latest_news(chat_id, keyword)

            if not articles:
                self.__bot.send_message(
                    chat_id,
                    f"❌ Sorry, no news found for *{keyword}*. Please try a different topic.",
                    parse_mode="Markdown"
                )
                return

            self.__user_keywords.setdefault(chat_id, set()).add(keyword)
            self.__waiting_for.discard(chat_id)

            self.__bot.send_message(
                chat_id,
                f"🔔 You'll now be notified about: *{keyword}*",
                parse_mode="Markdown"
            )
            self.__send_articles(chat_id, keyword)


    def __send_articles(self, chat_id, keyword):
        if chat_id in self.__blocked_topics:
            return

        articles = self.__fetcher.fetch_latest_news(chat_id, keyword)

        for title, link, published, thumbnail in articles:
            if chat_id in self.__blocked_topics:
                return

            try:
                caption = (
                    f"📰 *{self.__fetcher.escape_markdown(keyword.upper())}* \\({self.__fetcher.escape_markdown(published)}\\)\n"
                    f"• [{self.__fetcher.escape_markdown(title)}]({self.__fetcher.escape_markdown(link)})"
                )

                if thumbnail:
                    self.__bot.send_photo(chat_id, thumbnail, caption=caption, parse_mode="MarkdownV2")
                else:
                    self.__bot.send_message(chat_id, caption, parse_mode="MarkdownV2")

                time.sleep(self.__user_delays.get(chat_id, self.__delay))

            except Exception as e:
                print(f"⚠️ Error sending to {chat_id}: {e}")

    def __background_news_loop(self):
        while True:
            for chat_id, topics in list(self.__user_keywords.items()):
                if chat_id in self.__blocked_topics:
                    continue
                for topic in topics:
                    self.__send_articles(chat_id, topic)
                time.sleep(self.__user_delays.get(chat_id, self.__delay))

            for chat_id in list(self.__auto_users):
                if chat_id in self.__blocked_topics:
                    continue
                if chat_id not in self.__user_keywords:
                    self.__send_articles(chat_id, self.__default_keyword)
                time.sleep(self.__user_delays.get(chat_id, self.__delay))


    def run(self):
        self.__bot.polling()
if __name__ == "__main__":
    TelegramNews().run()
