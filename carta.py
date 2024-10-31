from dataclasses import dataclass


@dataclass
class Carta:
    naipe: str
    valor: str

    def __repr__(self) -> str:
        return f"{self.valor}{self.naipe}"