import sqlite3

from gymtracker.config import get_db_path


def get_connection():
    """Maakt een verbinding met de SQLite-database."""
    conn = sqlite3.connect(get_db_path())
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn