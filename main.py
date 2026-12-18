from gymtracker.database import create_tables
from gymtracker.menu import start_menu

if __name__ == "__main__":
    create_tables()
    start_menu()