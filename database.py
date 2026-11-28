
import sqlite3

def create_database():
    conn = sqlite3.connect("atlas.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_message TEXT,
            atlas_response TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()
    print("ATLAS database created successfully!")


def save_chat(user_message, atlas_response):
    conn = sqlite3.connect("atlas.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO chat_history (user_message, atlas_response) VALUES (?, ?)",
        (user_message, atlas_response)
    )

    conn.commit()
    conn.close()

def get_recent_chats(limit=6):
    conn = sqlite3.connect("atlas.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT user_message, atlas_response
        FROM chat_history
        ORDER BY id DESC
        LIMIT ?
        """,
        (limit,)
    )

    chats = cursor.fetchall()
    conn.close()

    return list(reversed(chats))

if __name__ == "__main__":
    create_database()
