import sqlite3
import threading

class DBManager:
    __instance = None
    __lock = threading.Lock()

    def __new__(cls):
        if cls.__instance is None:
            with cls.__lock:
                if cls.__instance is None:
                    cls.__instance = super(DBManager, cls).__new__(cls)
                    cls.__instance._initialized = False
                    cls.__instance._init_db()
                    cls.__instance._initialized = True
        return cls.__instance

    def __init__(self):
        pass

    def _init_db(self):
        try:
            self.conn = sqlite3.connect("newsbot.db", check_same_thread=False)
            self.cursor = self.conn.cursor()
            
            self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS sent_articles (
                chat_id INTEGER,
                title TEXT,
                PRIMARY KEY (chat_id, title)
            )
            """)
            
            self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS user_keywords (
                chat_id INTEGER,
                keyword TEXT,
                PRIMARY KEY (chat_id, keyword)
            )
            """)
            
            self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS auto_users (
                chat_id INTEGER PRIMARY KEY
            )
            """)
            
            self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS user_delays (
                chat_id INTEGER PRIMARY KEY,
                delay INTEGER
            )
            """)
            
            self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS blocked_users (
                chat_id INTEGER PRIMARY KEY
            )
            """)
            
            self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS waiting_users (
                chat_id INTEGER PRIMARY KEY
            )
            """)
            
            self.conn.commit()
            print("✅ Database initialized successfully")
            
        except sqlite3.Error as e:
            print(f"❌ Database initialization error: {e}")
            raise

    def _execute_query(self, query, params=None, fetch=False):
        try:
            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)
            
            if not fetch:
                self.conn.commit()
                return True
            else:
                return self.cursor.fetchall()
                
        except sqlite3.Error as e:
            print(f"❌ Database query error: {e}")
            return None if fetch else False

    def is_sent(self, chat_id, title):
        result = self._execute_query(
            "SELECT 1 FROM sent_articles WHERE chat_id=? AND title=?", 
            (chat_id, title), 
            fetch=True
        )
        return result is not None and len(result) > 0

    def save_sent(self, chat_id, title):
        return self._execute_query(
            "INSERT OR IGNORE INTO sent_articles (chat_id, title) VALUES (?, ?)", 
            (chat_id, title)
        )

    def delete_sent_by_chat(self, chat_id):
        return self._execute_query(
            "DELETE FROM sent_articles WHERE chat_id=?", 
            (chat_id,)
        )

    def add_keyword(self, chat_id, keyword):
        return self._execute_query(
            "INSERT OR IGNORE INTO user_keywords (chat_id, keyword) VALUES (?, ?)", 
            (chat_id, keyword)
        )

    def get_keywords(self, chat_id):
        result = self._execute_query(
            "SELECT keyword FROM user_keywords WHERE chat_id=?", 
            (chat_id,), 
            fetch=True
        )
        return [row[0] for row in result] if result else []

    def delete_keywords(self, chat_id):
        return self._execute_query(
            "DELETE FROM user_keywords WHERE chat_id=?", 
            (chat_id,)
        )

    def add_auto_user(self, chat_id):
        return self._execute_query(
            "INSERT OR IGNORE INTO auto_users (chat_id) VALUES (?)", 
            (chat_id,)
        )

    def remove_auto_user(self, chat_id):
        return self._execute_query(
            "DELETE FROM auto_users WHERE chat_id=?", 
            (chat_id,)
        )

    def get_auto_users(self):
        result = self._execute_query(
            "SELECT chat_id FROM auto_users", 
            fetch=True
        )
        return [row[0] for row in result] if result else []

    def set_user_delay(self, chat_id, delay):
        return self._execute_query(
            "REPLACE INTO user_delays (chat_id, delay) VALUES (?, ?)", 
            (chat_id, delay)
        )

    def get_user_delay(self, chat_id):
        result = self._execute_query(
            "SELECT delay FROM user_delays WHERE chat_id=?", 
            (chat_id,), 
            fetch=True
        )
        return result[0][0] if result and len(result) > 0 else 5

    def block_user(self, chat_id):
        return self._execute_query(
            "INSERT OR IGNORE INTO blocked_users (chat_id) VALUES (?)", 
            (chat_id,)
        )

    def unblock_user(self, chat_id):
        return self._execute_query(
            "DELETE FROM blocked_users WHERE chat_id=?", 
            (chat_id,)
        )

    def is_blocked(self, chat_id):
        result = self._execute_query(
            "SELECT 1 FROM blocked_users WHERE chat_id=?", 
            (chat_id,), 
            fetch=True
        )
        return result is not None and len(result) > 0

    def add_waiting(self, chat_id):
        return self._execute_query(
            "INSERT OR IGNORE INTO waiting_users (chat_id) VALUES (?)", 
            (chat_id,)
        )

    def remove_waiting(self, chat_id):
        return self._execute_query(
            "DELETE FROM waiting_users WHERE chat_id=?", 
            (chat_id,)
        )

    def is_waiting(self, chat_id):
        result = self._execute_query(
            "SELECT 1 FROM waiting_users WHERE chat_id=?", 
            (chat_id,), 
            fetch=True
        )
        return result is not None and len(result) > 0
        
    def get_all_chat_ids(self):
        result = self._execute_query(
            "SELECT DISTINCT chat_id FROM user_keywords", 
            fetch=True
        )
        return [row[0] for row in result] if result else []

    def close_connection(self):
        try:
            if hasattr(self, 'conn'):
                self.conn.close()
                print("✅ Database connection closed")
        except sqlite3.Error as e:
            print(f"❌ Error closing database: {e}")

    def __del__(self):
        self.close_connection()