import sqlite3
from datetime import datetime, timezone

connection = sqlite3.connect("chibot.db")
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS guild_config (
        guild_id INTEGER PRIMARY KEY,
        log_channel_id INTEGER
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS warnings (
        warning_id INTEGER PRIMARY KEY AUTOINCREMENT,
        guild_id INTEGER NOT NULL,
        user_id INTEGER NOT NULL,
        moderator_id INTEGER NOT NULL,
        reason TEXT NOT NULL,
        timestamp TEXT NOT NULL
    )
""")

connection.commit()

#tells the bot where to log 
def set_log_channel(guild_id: int, channel_id: int):
    cursor.execute(
        """
        INSERT INTO guild_config (guild_id, log_channel_id)
        VALUES (?, ?)
        ON CONFLICT(guild_id)
        DO UPDATE SET log_channel_id = excluded.log_channel_id
        """,
        (guild_id, channel_id)
    )

    connection.commit()

#select the correct channel
def get_log_channel(guild_id: int):
    cursor.execute(
        "SELECT log_channel_id FROM guild_config WHERE guild_id = ?",
        (guild_id,)
    )

    result = cursor.fetchone()

    return result[0] if result else None

#add a warning and log it
def add_warning(guild_id: int, user_id: int, moderator_id: int, reason: str):
    timestamp = datetime.now(timezone.utc).isoformat()

    cursor.execute(
        """
        INSERT INTO warnings (guild_id, user_id, moderator_id, reason, timestamp)
        VALUES (?, ?, ?, ?, ?)
        """,
        (guild_id, user_id, moderator_id, reason, timestamp)
    )

    connection.commit()

    return cursor.lastrowid

#retrieve the warnings to view
def get_warnings(guild_id: int, user_id: int):
    cursor.execute(
        """
        SELECT warning_id, moderator_id, reason, timestamp
        FROM warnings
        WHERE guild_id = ? AND user_id = ?
        ORDER BY warning_id DESC
        """,
        (guild_id, user_id)
    )

    return cursor.fetchall()

#remove specified warning
def remove_warning(guild_id: int, warning_id: int):
    cursor.execute(
        """
        DELETE FROM warnings
        WHERE guild_id = ? AND warning_id = ?
        RETURNING user_id, reason
        """,
        (guild_id, warning_id)
    )

    result = cursor.fetchone()
    connection.commit()

    return result if result else None

#reset the database
def reset_database():
    cursor.execute("DELETE FROM guild_config")
    cursor.execute("DELETE FROM warnings")

    connection.commit()