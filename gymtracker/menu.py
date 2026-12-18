from gymtracker.database import voeg_oefening_toe, zoek_oefening
from gymtracker.models.oefening import Oefening

def toon_menu():
    print("\n=== GYM TRACKER ===")
    print("1. Oefening toevoegen")
    print("2. Set loggen")
    print("3. Historiek bekijken")
    print("0. Stoppen")

def oefening_toevoegen():
    """Vraagt een nieuwe oefening en slaat ze op."""
    naam = input("Naam van de oefening: ").strip()
    if naam == "":
        print("De naam mag niet leeg zijn.")
        return

    if zoek_oefening(naam) is not None:
        print(f"{naam} bestaat al.")
        return

    spiergroep = input("Spiergroep (mag leeg zijn): ").strip()
    oefening = Oefening(naam, spiergroep)
    voeg_oefening_toe(oefening)
    print(f"Toegevoegd: {oefening}")
    
def start_menu():
    while True:
        toon_menu()
        keuze = input("Maak een keuze: ").strip()

        if keuze == "0":
            print("Tot de volgende training!")
            break
        elif keuze == "1":
            oefening_toevoegen()
        else:
            print("Ongeldige keuze, probeer opnieuw.")