from dataclasses import dataclass


@dataclass
class Trainingset:
    oefening_id: int
    datum: str
    gewicht: float
    reps: int
    id: int | None = None

    def volume(self):
        """Totaal verplaatst gewicht van set."""
        return self.gewicht * self.reps

    def geschat_1rm(self):
        """Schatting van 1 rep max"""
        return round(self.gewicht * (1 + self.reps / 30), 1)

    def __str__(self):
        return f"{self.datum}: {self.reps} x {self.gewicht} kg"


if __name__ == "__main__":
    test_set = Trainingset(1, "2026-12-17", 100, 5)
    print(test_set)
    print(f"Volume: {test_set.volume()} (verwacht: 500)")
    print(f"Geschat 1RM: {test_set.geschat_1rm()} (verwacht: 116.7)")