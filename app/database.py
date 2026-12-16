
import sqlite3
from pathlib import Path
from contextlib import contextmanager


# Keep the database in the project root
DB_PATH = Path(__file__).resolve().parent.parent / "chatbot.db"


@contextmanager
def get_connection():
    connection = sqlite3.connect(DB_PATH)

    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def create_chat_history_table():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS chat_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                conversation_id TEXT NOT NULL,
                role TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def create_conversations_table():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS conversations (
                conversation_id TEXT PRIMARY KEY,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def create_conversation(conversation_id):
    with get_connection() as connection:
        connection.execute(
            "INSERT INTO conversations (conversation_id) VALUES (?)",
            (conversation_id,)
        )


def conversation_exists(conversation_id):
    with get_connection() as connection:
        record = connection.execute(
            "SELECT 1 FROM conversations WHERE conversation_id = ?",
            (conversation_id,)
        ).fetchone()

        return record is not None


def save_message(conversation_id, role, message):
    with get_connection() as connection:
        connection.execute("""
            INSERT INTO chat_history (conversation_id, role, message)
            VALUES (?, ?, ?)
        """, (conversation_id, role, message))


def get_messages(conversation_id):
    with get_connection() as connection:
        records = connection.execute("""
            SELECT *
            FROM chat_history
            WHERE conversation_id = ?
            ORDER BY id ASC
        """, (conversation_id,)).fetchall()

        return records


def get_all_conversations():
    with get_connection() as connection:
        records = connection.execute("""
            SELECT
                conversations.conversation_id,
                conversations.created_at,
(
    SELECT
        CASE
            WHEN LENGTH(message) > 30
            THEN SUBSTR(message, 1, 30) || '...'
            ELSE message
        END
    FROM chat_history
    WHERE chat_history.conversation_id = conversations.conversation_id
      AND role = 'user'
    ORDER BY id ASC
    LIMIT 1
) AS title
            FROM conversations
  WHERE EXISTS (
    SELECT 1
    FROM chat_history
    WHERE chat_history.conversation_id = conversations.conversation_id
      AND role = 'user'
)
        """).fetchall()

        return records
    
def clear_conversation(conversation_id):
    with get_connection() as connection:
        connection.execute(
            """
            DELETE FROM chat_history
            WHERE conversation_id = ?
            """,
            (conversation_id,)
        )

def delete_conversation(conversation_id):
    with get_connection() as connection:

        # Delete all messages belonging to this conversation
        connection.execute(
            """
            DELETE FROM chat_history
            WHERE conversation_id = ?
            """,
            (conversation_id,)
        )

        # Delete the conversation itself
        connection.execute(
            """
            DELETE FROM conversations
            WHERE conversation_id = ?
            """,
            (conversation_id,)
        )