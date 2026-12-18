def toon_menu():
    print("\n=== GYM TRACKER ===")
    print("1. Oefening toevoegen")
    print("2. Set loggen")
    print("3. Historiek bekijken")
    print("0. Stoppen")


def start_menu():
    while True:
        toon_menu()
        keuze = input("Maak een keuze: ").strip()

        if keuze == "0":
            print("Tot de volgende training!")
            break
        else:
            print("Ongeldige keuze, probeer opnieuw.")