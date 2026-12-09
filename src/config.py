import sqlite3

connection = sqlite3.connect("chibot.db")
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS guild_config (
        guild_id INTEGER PRIMARY KEY,
        log_channel_id INTEGER
    )
""")

connection.commit()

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

def get_log_channel(guild_id: int):
    cursor.execute(
        "SELECT log_channel_id FROM guild_config WHERE guild_id = ?",
        (guild_id,)
    )

    result = cursor.fetchone()

    return result[0] if result else None