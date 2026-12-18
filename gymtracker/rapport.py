import csv

from gymtracker.database import haal_oefeningen_op, haal_sets_op

RAPPORT_BESTAND = "data/rapport.csv"


def met_komma(getal):
    """Zet getal om naar tekst met een komma."""
    return str(getal).replace(".", ",")


def maak_rapport():
    """Schrijft alle sets naar CSV-bestand en geeft het aantal sets terug."""
    aantal = 0
    with open(RAPPORT_BESTAND, "w", newline="", encoding="utf-8-sig") as bestand:
        writer = csv.writer(bestand, delimiter=";")
        writer.writerow(
            ["Oefening", "Spiergroep", "Datum", "Gewicht (kg)", "Reps", "Volume (kg)", "Geschat 1RM (kg)"]
        )

        for oefening in haal_oefeningen_op():
            for trainingset in haal_sets_op(oefening.id):
                writer.writerow([
                    oefening.naam,
                    oefening.spiergroep,
                    trainingset.datum,
                    met_komma(trainingset.gewicht),
                    trainingset.reps,
                    met_komma(trainingset.volume()),
                    met_komma(trainingset.geschat_1rm()),
                ])
                aantal += 1
    return aantal