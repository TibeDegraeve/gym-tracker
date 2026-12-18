from datetime import date, datetime

from gymtracker.database import (
    haal_oefeningen_op,
    haal_sets_op,
    verwijder_set,
    voeg_oefening_toe,
    voeg_set_toe,
    wijzig_set,
    zoek_oefening,
)
from gymtracker.models.oefening import Oefening
from gymtracker.models.trainingset import Trainingset
from gymtracker.rapport import RAPPORT_BESTAND, maak_rapport

def toon_menu():
    print("\n=== GYM TRACKER ===")
    print("1. Oefening toevoegen")
    print("2. Set loggen")
    print("3. Historiek bekijken")
    print("4. Set aanpassen")
    print("5. Set verwijderen")
    print("6. CSV-rapport maken")
    print("0. Stoppen")

def oefening_toevoegen():
    """Vraagt een nieuwe oefening en slaat ze op."""
    naam = input("Naam van de oefening: ").strip()
    if naam == "":
        print("De naam mag niet leeg zijn.")
        return

    if naam.isdigit():
        print("De naam mag niet enkel uit cijfers bestaan.")
        return

    if zoek_oefening(naam) is not None:
        print(f"{naam} bestaat al.")
        return

    spiergroep = input("Spiergroep (mag leeg zijn): ").strip()
    oefening = Oefening(naam, spiergroep)
    voeg_oefening_toe(oefening)
    print(f"Toegevoegd: {oefening}")
    
def kies_oefening():
    """Laat gebruiker oefening kiezen."""
    oefeningen = haal_oefeningen_op()
    if not oefeningen:
        print("Er zijn geen oefeningen. Voeg eerst een toe.")
        return None

    for nummer, oefening in enumerate(oefeningen, start=1):
        print(f"{nummer}. {oefening}")

    try:
        keuze = int(input("Nummer van de oefening: "))
    except ValueError:
        print("Geef een getal in.")
        return None

    if keuze < 1 or keuze > len(oefeningen):
        print("Dat nummer bestaat niet.")
        return None
    return oefeningen[keuze - 1]


def vraag_gewicht_en_reps():
    """Vraagt gewicht en reps, geeft None terug bij foute invoer."""
    try:
        gewicht = float(input("Gewicht (kg): ").replace(",", "."))
        reps = int(input("Aantal reps: "))
    except ValueError:
        print("Gewicht en reps moeten getallen zijn.")
        return None

    if not 0 <= gewicht <= 1000:
        print("Het gewicht moet tussen 0 en 1000 kg liggen.")
        return None
    if not 1 <= reps <= 1000:
        print("Het aantal reps moet tussen 1 en 1000 liggen.")
        return None
    return gewicht, reps

def vraag_datum():
    """Vraagt datum."""
    tekst = input("Datum (DD-MM-JJJJ, leeg = vandaag): ").strip()
    if tekst == "":
        return date.today().isoformat()

    try:
        datum = datetime.strptime(tekst, "%d-%m-%Y").date()
    except ValueError:
        print("Geef een geldige datum in, bv. 18-12-2026.")
        return None

    if datum > date.today():
        print("De datum mag niet in de toekomst liggen.")
        return None
    return datum.isoformat()


def set_loggen():
    """Vraagt gewicht en reps en slaat de set op met een datum."""
    oefening = kies_oefening()
    if oefening is None:
        return

    invoer = vraag_gewicht_en_reps()
    if invoer is None:
        return
    gewicht, reps = invoer

    datum = vraag_datum()
    if datum is None:
        return

    trainingset = Trainingset(oefening.id, datum, gewicht, reps)
    voeg_set_toe(trainingset)
    print(f"Opgeslagen: {oefening.naam} - {trainingset}")
    
def toon_historiek():
    """Toont alle sets van gekozen oefening."""
    oefening = kies_oefening()
    if oefening is None:
        return

    sets = haal_sets_op(oefening.id)
    if not sets:
        print(f"Nog geen sets voor {oefening.naam}.")
        return

    print(f"\nHistoriek van {oefening.naam}:")
    for trainingset in sets:
        print(
            f"{trainingset} | volume: {trainingset.volume()} kg"
            f" | geschat 1RM: {trainingset.geschat_1rm():.1f} kg"
        )    

def kies_set():
    """Laat gebruiker een oefening en daarna een set kiezen."""
    oefening = kies_oefening()
    if oefening is None:
        return None

    sets = haal_sets_op(oefening.id)
    if not sets:
        print(f"Nog geen sets voor {oefening.naam}.")
        return None

    for nummer, trainingset in enumerate(sets, start=1):
        print(f"{nummer}. {trainingset}")

    try:
        keuze = int(input("Nummer van de set: "))
    except ValueError:
        print("Geef een getal in.")
        return None

    if keuze < 1 or keuze > len(sets):
        print("Dat nummer bestaat niet.")
        return None
    return sets[keuze - 1]


def set_aanpassen():
    """Geeft bestaande set nieuw gewicht en aantal reps."""
    trainingset = kies_set()
    if trainingset is None:
        return

    invoer = vraag_gewicht_en_reps()
    if invoer is None:
        return
    gewicht, reps = invoer

    trainingset.gewicht = gewicht
    trainingset.reps = reps
    wijzig_set(trainingset)
    print(f"Aangepast: {trainingset}")


def set_verwijderen():
    """Verwijdert set nadat de gebruiker dat bevestigt."""
    trainingset = kies_set()
    if trainingset is None:
        return

    antwoord = input(f"Set '{trainingset}' verwijderen? (j/n): ").strip().lower()
    if antwoord != "j":
        print("Niets verwijderd.")
        return

    verwijder_set(trainingset.id)
    print("Set verwijderd.")

def rapport_maken():
    """Maakt CSV-rapport."""
    try:
        aantal = maak_rapport()
    except PermissionError:
        print("Het rapport staat nog open in Excel. Sluit het en probeer opnieuw.")
        return
    print(f"Rapport met {aantal} sets opgeslagen in {RAPPORT_BESTAND}")
    
def start_menu():
    while True:
        toon_menu()
        keuze = input("Maak een keuze: ").strip()

        if keuze == "0":
            print("Tot de volgende training!")
            break
        elif keuze == "1":
            oefening_toevoegen()
        elif keuze == "2":
            set_loggen()
        elif keuze == "3":
            toon_historiek()
        elif keuze == "4":
            set_aanpassen()
        elif keuze == "5":
            set_verwijderen()
        elif keuze == "6":
            rapport_maken()
        else:
            print("Ongeldige keuze, probeer opnieuw.")