import sqlite3
import logging

logger = logging.getLogger(__name__)

class Database:
    def __init__(self, db_path="bot_history.db"):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self.cursor = self.conn.cursor()
        self._create_tables()
    
    def _create_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                text TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        self.conn.commit()
        logger.info("Database tables created")
    
    def save_message(self, user_id: int, text: str):
        self.cursor.execute(
            "INSERT INTO messages (user_id, text) VALUES (?, ?)",
            (user_id, text)
        )
        self.conn.commit()
        logger.info(f"Message from user {user_id} saved to DB")
    
    def get_history(self, user_id: int, limit: int = 5):
        self.cursor.execute(
            "SELECT text FROM messages WHERE user_id = ? ORDER BY id DESC LIMIT ?",
            (user_id, limit)
        )
        rows = self.cursor.fetchall()
        logger.info(f"History fetched for user {user_id}, {len(rows)} messages")
        return [row[0] for row in reversed(rows)]
    
    def clear_history(self, user_id: int):
        self.cursor.execute(
            "DELETE FROM messages WHERE user_id = ?",
            (user_id,)
        )
        self.conn.commit()
        logger.info(f"History cleared for user {user_id}")
    
    def close(self):
        self.conn.close()
        logger.info("Database connection closed")

db = Database()
