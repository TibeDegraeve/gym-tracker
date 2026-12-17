import sqlite3

from gymtracker.config import get_db_path
from gymtracker.models.oefening import Oefening
from gymtracker.models.trainingset import Trainingset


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

def voeg_oefening_toe(oefening):
    """Slaat een nieuwe oefening op en geeft ze haar id."""
    conn = get_connection()
    try:
        cursor = conn.execute(
            "INSERT INTO oefeningen (naam, spiergroep) VALUES (?, ?)",
            (oefening.naam, oefening.spiergroep),
        )
        conn.commit()
        oefening.id = cursor.lastrowid
    finally:
        conn.close()


def haal_oefeningen_op():
    """Geeft een lijst van alle oefeningen, gesorteerd op naam."""
    conn = get_connection()
    try:
        rijen = conn.execute(
            "SELECT id, naam, spiergroep FROM oefeningen ORDER BY naam"
        ).fetchall()
    finally:
        conn.close()

    oefeningen = []
    for rij in rijen:
        oefeningen.append(Oefening(rij["naam"], rij["spiergroep"], rij["id"]))
    return oefeningen


def zoek_oefening(naam):
    """Zoekt een oefening op naam. Geeft None als ze niet bestaat."""
    conn = get_connection()
    try:
        rij = conn.execute(
            "SELECT id, naam, spiergroep FROM oefeningen WHERE naam = ?",
            (naam,),
        ).fetchone()
    finally:
        conn.close()

    if rij is None:
        return None
    return Oefening(rij["naam"], rij["spiergroep"], rij["id"])