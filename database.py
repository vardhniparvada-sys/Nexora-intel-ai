import sqlite3

DB_NAME = "nexora_news.db"


def initialize_db():
    conn = sqlite3.connect(DB_NAME)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS news (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            link TEXT UNIQUE,
            source TEXT,
            published TEXT,
            timestamp INTEGER,
            summary TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_news(news):
    conn = sqlite3.connect(DB_NAME)

    for article in news:
        conn.execute("""
            INSERT OR IGNORE INTO news
            (title, link, source, published, timestamp, summary)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            article["title"],
            article["link"],
            article["source"],
            article["published"],
            article["timestamp"],
            article["summary"]
        ))

    conn.commit()
    conn.close() 
def get_all_news():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row

    rows = conn.execute("""
        SELECT * FROM news
        ORDER BY timestamp DESC
    """).fetchall()

    conn.close()
    return [dict(row) for row in rows]