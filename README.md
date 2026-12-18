# Gym Tracker

Een command line applicatie in Python om je krachttraining bij te houden.
Je bewaart je oefeningen en logt per set het gewicht, de reps en de datum.

## Functies

- Oefeningen toevoegen
- Sets loggen, met de datum van vandaag of een andere datum
- Historiek per oefening bekijken, met volume en geschat 1RM
- Sets aanpassen en verwijderen
- Een CSV-rapport maken van alle sets

Het geschat 1RM is het gewicht dat je ongeveer 1 keer kan opheffen,
berekend met de formule van Epley: `gewicht * (1 + reps / 30)`.

## Installatie

Je hebt Python 3.10 of hoger nodig. De commando's zijn voor PowerShell.

```powershell
git clone https://github.com/TibeDegraeve/gym-tracker.git
cd gym-tracker
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy config.example.ini config.ini
python main.py
```

`requirements.txt` is leeg omdat de app enkel standaardmodules van Python gebruikt.
Start de app altijd vanuit de map `gym-tracker`.

## Settings file

De app leest haar instellingen uit `config.ini`. Dat bestand staat niet in de
repository. Kopieer daarom `config.example.ini` naar `config.ini`:

```ini
[database]
path = data/gym.db
```

`path` is de locatie van de SQLite-database.

## Database

De database en de tabellen worden automatisch aangemaakt bij de eerste start.
Wil je de voorbeelddatabase gebruiken? Zet `voorbeeld.db` in de map `data` en
pas `config.ini` aan:

```ini
[database]
path = data/voorbeeld.db
```

| Tabel | Kolommen |
|---|---|
| `oefeningen` | id, naam, spiergroep |
| `sets` | id, oefening_id, datum, gewicht, reps |

Elke set hoort bij één oefening via `oefening_id`.

## Rapport

Optie 6 in het menu maakt `data/rapport.csv`, dat je met Excel kunt openen.

## Structuur

| Bestand | Laag |
|---|---|
| `main.py` | Start de applicatie |
| `gymtracker/menu.py` | UI Layer |
| `gymtracker/rapport.py` | Service Layer |
| `gymtracker/database.py` | Data Access Layer |
| `gymtracker/models/` | Domain Layer |
| `gymtracker/config.py` | Leest de settings file |