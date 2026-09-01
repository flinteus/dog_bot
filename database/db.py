import sqlite3

conn = sqlite3.connect("bot_history.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    text TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")
conn.commit()


def save_message(user_id, text):
    cursor.execute(
        "INSERT INTO messages (user_id, text) VALUES (?, ?)", (user_id, text)
    )
    conn.commit()


def get_history(user_id: int, limit=5):
    cursor.execute(
        "SELECT text FROM messages WHERE user_id = ? ORDER BY id DESC LIMIT ?",
        (user_id, limit),
    )
    rows = cursor.fetchall()
    return [row[0] for row in reversed(rows)]
