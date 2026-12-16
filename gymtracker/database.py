import sqlite3

from gymtracker.config import get_db_path


def get_connection():
    """Maakt een verbinding met de SQLite-database."""
    conn = sqlite3.connect(get_db_path())
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def create_tables():
    """Maakt de tabellen aan als ze nog niet bestaan."""
    conn = get_connection()
    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS oefeningen (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                naam TEXT NOT NULL UNIQUE,
                spiergroep TEXT
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS sets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                oefening_id INTEGER NOT NULL,
                datum TEXT NOT NULL,
                gewicht REAL NOT NULL,
                reps INTEGER NOT NULL,
                FOREIGN KEY (oefening_id) REFERENCES oefeningen (id)
            )
        """)
        conn.commit()
    finally:
        conn.close()