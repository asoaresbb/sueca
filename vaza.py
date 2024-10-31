from dataclasses import dataclass
from carta import Carta

class Vaza:
    _cartas_jogadas: list[Carta]

    def __init__(self):
        self.cartas_jogadas = []

    def __str__(self):
        return str(self.cartas_jogadas)

    def adiciona_carta(self, carta_jogada: Carta):
        self.cartas_jogadas.append(carta_jogada)



