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
    """Slaat nieuwe oefening op en geeft id."""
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
    """Geef lijst van alle oefeningen gesorteerd op naam."""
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
    """Zoekt een oefening op naam."""
    conn = get_connection()
    try:
        rij = conn.execute(
            "SELECT id, naam, spiergroep FROM oefeningen WHERE LOWER(naam) = LOWER(?)",
            (naam,),
        ).fetchone()
    finally:
        conn.close()

    if rij is None:
        return None
    return Oefening(rij["naam"], rij["spiergroep"], rij["id"])

def voeg_set_toe(trainingset):
    """Slaat een nieuwe set op en geeft ze haar id."""
    conn = get_connection()
    try:
        cursor = conn.execute(
            "INSERT INTO sets (oefening_id, datum, gewicht, reps) VALUES (?, ?, ?, ?)",
            (trainingset.oefening_id, trainingset.datum, trainingset.gewicht, trainingset.reps),
        )
        conn.commit()
        trainingset.id = cursor.lastrowid
    finally:
        conn.close()


def haal_sets_op(oefening_id):
    """Geeft alle sets van één oefening, nieuwste eerst."""
    conn = get_connection()
    try:
        rijen = conn.execute(
            "SELECT id, oefening_id, datum, gewicht, reps FROM sets "
            "WHERE oefening_id = ? ORDER BY datum DESC, id DESC",
            (oefening_id,),
        ).fetchall()
    finally:
        conn.close()

    sets = []
    for rij in rijen:
        sets.append(Trainingset(rij["oefening_id"], rij["datum"], rij["gewicht"], rij["reps"], rij["id"]))
    return sets

def wijzig_set(trainingset):
    """Past het gewicht en de reps van bestaande set aan."""
    conn = get_connection()
    try:
        conn.execute(
            "UPDATE sets SET gewicht = ?, reps = ? WHERE id = ?",
            (trainingset.gewicht, trainingset.reps, trainingset.id),
        )
        conn.commit()
    finally:
        conn.close()
        

def verwijder_set(set_id):
    """Verwijdert set uit de database."""
    conn = get_connection()
    try:
        conn.execute("DELETE FROM sets WHERE id = ?", (set_id,))
        conn.commit()
    finally:
        conn.close()