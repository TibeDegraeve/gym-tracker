from dataclasses import dataclass


@dataclass
class Oefening:
    naam: str
    spiergroep: str = ""
    id: int | None = None

    def __str__(self):
        if self.spiergroep:
            return f"{self.naam} ({self.spiergroep})"
        return self.naam


if __name__ == "__main__":
    squat = Oefening("Squat", "Benen")
    print(squat)
    print(repr(squat))