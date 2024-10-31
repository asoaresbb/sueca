from dataclasses import dataclass


@dataclass
class Carta:
    naipe: str
    valor: str

    def __str__(self):
        return f"{self.valor}{self.naipe}"