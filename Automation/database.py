import sqlite3
import os

class DBManager:
    def __init__(self, chat_id):
        self.chat_id = chat_id
        os.makedirs("databases", exist_ok=True)
        self.db_path = f"Automation/databases/user_{chat_id}.db"

        try:
            self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
            self.cursor = self.conn.cursor()
            self._init_db()
            print(f"✅ Database initialized for user {chat_id}")
        except sqlite3.Error as e:
            print(f"❌ Database initialization error for user {chat_id}: {e}")
            raise

    def _init_db(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS sent_articles (
            title TEXT PRIMARY KEY
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_keywords (
            keyword TEXT PRIMARY KEY
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS settings (
            key TEXT PRIMARY KEY,
            value TEXT
        )
        """)

        self.conn.commit()

    def _execute_query(self, query, params=None, fetch=False):
        try:
            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)

            if fetch:
                return self.cursor.fetchall()
            else:
                self.conn.commit()
                return True
        except sqlite3.Error as e:
            print(f"❌ DB error for user {self.chat_id}: {e}")
            return None if fetch else False

    def add_keyword(self, keyword):
        return self._execute_query(
            "INSERT OR IGNORE INTO user_keywords (keyword) VALUES (?)", (keyword,)
        )

    def get_keywords(self):
        result = self._execute_query(
            "SELECT keyword FROM user_keywords", fetch=True
        )
        return [row[0] for row in result] if result else []

    def delete_keywords(self):
        return self._execute_query("DELETE FROM user_keywords")

    def is_sent(self, title):
        result = self._execute_query(
            "SELECT 1 FROM sent_articles WHERE title = ?", (title,), fetch=True
        )
        return result is not None and len(result) > 0

    def save_sent(self, title):
        return self._execute_query(
            "INSERT OR IGNORE INTO sent_articles (title) VALUES (?)", (title,)
        )

    def delete_sent(self):
        return self._execute_query("DELETE FROM sent_articles")

    def set_user_delay(self, delay):
        return self._execute_query(
            "INSERT OR REPLACE INTO settings (key, value) VALUES ('delay', ?)", (str(delay),)
        )

    def get_user_delay(self):
        result = self._execute_query(
            "SELECT value FROM settings WHERE key = 'delay'", fetch=True
        )
        return int(result[0][0]) if result else 5

    def block_user(self):
        return self._execute_query(
            "INSERT OR REPLACE INTO settings (key, value) VALUES ('blocked', '1')"
        )

    def unblock_user(self):
        return self._execute_query(
            "INSERT OR REPLACE INTO settings (key, value) VALUES ('blocked', '0')"
        )

    def is_blocked(self):
        result = self._execute_query(
            "SELECT value FROM settings WHERE key = 'blocked'", fetch=True
        )
        return result and result[0][0] == '1'

    def close_connection(self):
        try:
            self.conn.close()
            print(f"✅ Closed DB for user {self.chat_id}")
        except sqlite3.Error as e:
            print(f"❌ Error closing DB for user {self.chat_id}: {e}")

    def __del__(self):
        self.close_connection()
