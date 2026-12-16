import configparser
import sys

CONFIG_BESTAND = "config.ini"


def get_db_path():
    """Leest het pad naar de database uit config.ini."""
    config = configparser.ConfigParser()
    gevonden = config.read(CONFIG_BESTAND)

    if not gevonden:
        print(f"Fout: {CONFIG_BESTAND} niet gevonden.")
        print("Kopieer config.example.ini naar config.ini en probeer opnieuw.")
        sys.exit(1)

    return config["database"]["path"]