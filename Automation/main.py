import re
import os
import time
import feedparser
import urllib.parse
import telebot
from database import DBManager
from dotenv import load_dotenv
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from datetime import datetime, timezone, timedelta

class NewsFetcher:
    def __init__(self):
        pass

    def is_valid_keyword(self, keyword):
        return bool(re.fullmatch(r"[A-Za-z\s\-]{3,}", keyword))

    def escape_markdown(self, text):
        escape_chars = r'\_*[]()~`>#+-=|{}.!'
        return ''.join(f'\\{c}' if c in escape_chars else c for c in text)

    def fetch_latest_news(self, chat_id, keyword):
        try:
            encoded = urllib.parse.quote(keyword)
            url = f"https://news.google.com/rss/search?q={encoded}"
            
            print(f"🔍 Fetching news for '{keyword}' (chat_id: {chat_id})")
            feed = feedparser.parse(url)

            if not feed.entries:
                print(f"⚠️ No articles found for '{keyword}'")
                return []

            db = DBManager(chat_id)
            new_articles = []
            
            for entry in feed.entries:
                title = entry.title
                link = entry.link
                published_raw = entry.get("published_parsed")

                if published_raw:
                    try:
                        utc_dt = datetime.fromtimestamp(time.mktime(published_raw), tz=timezone.utc)
                        pht_dt = utc_dt.astimezone(timezone(timedelta(hours=8)))
                        published = pht_dt.strftime("%b %d, %Y %I:%M %p") + " PHT"
                    except Exception as e:
                        print(f"⚠️ Date parsing error: {e}")
                        published = "No date"
                else:
                    published = "No date"

                thumbnail = None
                try:
                    if "media_thumbnail" in entry:
                        thumbnail = entry.media_thumbnail[0]['url']
                    elif "media_content" in entry:
                        thumbnail = entry.media_content[0]['url']
                    else:
                        for l in entry.get("links", []):
                            if "image" in l.get("type", ""):
                                thumbnail = l.get("href")
                                break
                except Exception as e:
                    print(f"⚠️ Thumbnail extraction error: {e}")

                if not db.is_sent(title):
                    new_articles.append((title, link, published, thumbnail))
                    db.save_sent(title)

            db.close_connection()
            print(f"📰 Found {len(new_articles)} new articles for '{keyword}'")
            return new_articles
            
        except Exception as e:
            print(f"❌ Error fetching news for '{keyword}': {e}")
            return []

class TelegramNews:
    def __init__(self):
        load_dotenv()
        api_token = os.getenv("API_TOKEN")
        if not api_token:
            raise ValueError("❌ API_TOKEN not found in environment variables")
            
        self.__bot = telebot.TeleBot(api_token)
        self.__fetcher = NewsFetcher()
        
        self.set_handlers()
        print("✅ Telegram News Bot initialized successfully")

    def set_handlers(self):
        def start_keyboard():
            keyboard = InlineKeyboardMarkup()
            keyboard.row(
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
                "5. The bot will fetch the latest news about your topic when you enter it.\n\n"
                "_There are no special commands—just type your topic and let the bot do the rest!_"
            )

        @self.__bot.message_handler(commands=['start', 'help'])
        def start(message):
            chat_id = message.chat.id
            print(f"👤 User {chat_id} started the bot")

            db = DBManager(chat_id)
            db.unblock_user()
            db.delete_keywords()
            db.set_user_delay(5)
            db.delete_sent()
            db.close_connection()
            
            try:
                self.__bot.send_message(
                    chat_id,
                    "👋 Welcome! I'm a news bot.\nChoose an option:",
                    parse_mode="Markdown",
                    reply_markup=start_keyboard()
                )
            except Exception as e:
                print(f"❌ Error sending start message to {chat_id}: {e}")

        @self.__bot.message_handler(commands=['stop'])
        def stop_notifications(message):
            chat_id = message.chat.id
            print(f"🛑 User {chat_id} stopped notifications")

            db = DBManager(chat_id)
            db.block_user()
            db.delete_keywords()
            db.set_user_delay(5)
            db.delete_sent()
            db.close_connection()
            
            try:
                self.__bot.send_message(
                    chat_id,
                    "❌ Notifications have been stopped for all topics.\nUse /start to begin again."
                )
            except Exception as e:
                print(f"❌ Error sending stop message to {chat_id}: {e}")

        @self.__bot.message_handler(commands=['delay'])
        def set_delay(message):
            chat_id = message.chat.id
            
            try:
                parts = message.text.split()
                if len(parts) == 2 and parts[1].isdigit():
                    delay = int(parts[1])
                    delay = max(1, delay)
                    
                    db = DBManager(chat_id)
                    db.set_user_delay(delay)
                    db.close_connection()
                    
                    self.__bot.send_message(
                        chat_id, 
                        f"⏱️ Notification delay set to {delay} seconds."
                    )
                    print(f"⏱️ User {chat_id} set delay to {delay} seconds")
                else:
                    self.__bot.send_message(
                        chat_id, 
                        "❌ Usage: /delay <seconds>\nExample: /delay 10"
                    )
            except Exception as e:
                print(f"❌ Error setting delay for {chat_id}: {e}")
                self.__bot.send_message(chat_id, "❌ Error setting delay. Please try again.")

        @self.__bot.callback_query_handler(func=lambda call: True)
        def handle_callback(call):
            chat_id = call.message.chat.id
            data = call.data
            
            print(f"🔘 User {chat_id} pressed button: {data}")

            db = DBManager(chat_id)
            is_blocked = db.is_blocked()
            db.close_connection()

            if is_blocked:
                try:
                    self.__bot.send_message(
                        chat_id, 
                        "❌ Notifications are currently stopped. Use /start to resume."
                    )
                except Exception as e:
                    print(f"❌ Error sending blocked message to {chat_id}: {e}")
                
                self.__bot.answer_callback_query(call.id)
                return

            try:
                if data == "howtouse":
                    self.__bot.send_message(
                        chat_id, 
                        how_to_use(), 
                        parse_mode="Markdown", 
                        reply_markup=start_keyboard()
                    )
                    
                elif data == "_about":
                    self.__bot.send_message(
                        chat_id, 
                        "✏️ What topic do you want to be notified about?"
                    )

            except Exception as e:
                print(f"❌ Error handling callback {data} for {chat_id}: {e}")

            self.__bot.answer_callback_query(call.id)

        @self.__bot.message_handler(func=lambda message: True)
        def handle_keyword(message):
            if message.text.strip().startswith('/'):
                return
                
            keyword = message.text.strip()
            chat_id = message.chat.id
            
            print(f"📝 User {chat_id} sent keyword: '{keyword}'")

            db = DBManager(chat_id)
            is_blocked = db.is_blocked()
            db.close_connection()

            if is_blocked:
                try:
                    self.__bot.send_message(
                        chat_id,
                        "❌ Notifications are currently stopped. Use /start to resume."
                    )
                except Exception as e:
                    print(f"❌ Error sending blocked message to {chat_id}: {e}")
                return

            if keyword.lower() in {'start', 'stop', 'delay', 'help'}:
                try:
                    self.__bot.send_message(
                        chat_id, 
                        "❌ That looks like a command. Please enter a different topic."
                    )
                except Exception as e:
                    print(f"❌ Error sending command warning to {chat_id}: {e}")
                return

            if not self.__fetcher.is_valid_keyword(keyword):
                try:
                    self.__bot.send_message(
                        chat_id,
                        "❌ Invalid topic. Please use only letters, spaces, or hyphens (3+ characters).\n"
                        "✅ Examples: `taal volcano`, `earthquake Philippines`, `weather update`",
                        parse_mode="Markdown"
                    )
                except Exception as e:
                    print(f"❌ Error sending validation message to {chat_id}: {e}")
                return

            db = DBManager(chat_id)
            db.delete_keywords()
            db.delete_sent()
            db.add_keyword(keyword)
            db.close_connection()
            
            try:
                self.__bot.send_message(
                    chat_id,
                    f"🔔 You'll now be notified about: *{keyword}*\n"
                    "⏳ Fetching latest articles...",
                    parse_mode="Markdown"
                )
            except Exception as e:
                print(f"❌ Error sending confirmation to {chat_id}: {e}")
            
            self.__send_articles(chat_id, keyword)

    def __send_articles(self, chat_id, keyword):
        db = DBManager(chat_id)
        if db.is_blocked():
            db.close_connection()
            return

        user_delay = db.get_user_delay()
        db.close_connection()

        try:
            articles = self.__fetcher.fetch_latest_news(chat_id, keyword)

            if not articles:
                print(f"📭 No new articles found for '{keyword}' (chat_id: {chat_id})")
                try:
                    self.__bot.send_message(
                        chat_id,
                        "📭 No new articles found for this topic. The bot will continue monitoring for updates."
                    )
                except Exception as e:
                    print(f"❌ Error sending no articles message to {chat_id}: {e}")
                return

            print(f"📤 Sending {len(articles)} articles with {user_delay}s delay between each")

            for i, (title, link, published, thumbnail) in enumerate(articles):
                db = DBManager(chat_id)
                if db.is_blocked():
                    print(f"🛑 User {chat_id} blocked during article sending")
                    db.close_connection()
                    return
                db.close_connection()

                try:
                    caption = (
                        f"📰 *{self.__fetcher.escape_markdown(keyword.upper())}* "
                        f"\\({self.__fetcher.escape_markdown(published)}\\)\n"
                        f"• [{self.__fetcher.escape_markdown(title)}]({self.__fetcher.escape_markdown(link)})"
                    )

                    if thumbnail:
                        try:
                            self.__bot.send_photo(
                                chat_id, 
                                thumbnail, 
                                caption=caption, 
                                parse_mode="MarkdownV2"
                            )
                        except Exception as img_error:
                            print(f"⚠️ Failed to send photo, sending text instead: {img_error}")
                            self.__bot.send_message(
                                chat_id, 
                                caption, 
                                parse_mode="MarkdownV2",
                                disable_web_page_preview=False
                            )
                    else:
                        self.__bot.send_message(
                            chat_id, 
                            caption, 
                            parse_mode="MarkdownV2",
                            disable_web_page_preview=False
                        )
                    
                    print(f"📤 Article {i+1}/{len(articles)} sent to {chat_id}: {title[:50]}...")
                    
                    if i < len(articles) - 1:
                        print(f"⏳ Waiting {user_delay} seconds before next article...")
                        time.sleep(user_delay)

                except Exception as e:
                    print(f"❌ Error sending article to {chat_id}: {e}")

        except Exception as e:
            print(f"❌ Error in __send_articles for {chat_id}: {e}")

    def run(self):
        print("🚀 Starting Telegram News Bot...")
        try:
            self.__bot.polling(none_stop=True, interval=0, timeout=20)
        except Exception as e:
            print(f"❌ Error running bot: {e}")
            raise

if __name__ == "__main__":
    try:
        bot = TelegramNews()
        bot.run()
    except KeyboardInterrupt:
        print("🛑 Bot stopped by user")
    except Exception as e:
        print(f"❌ Fatal error: {e}")
    finally:
        print("🔄 Bot shutdown complete")