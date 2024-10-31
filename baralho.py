from carta import Carta
import random

from jogador import Jogador

type Vaza = map[Jogador, Carta]

class Baralho:
    _cartas: list[Carta]

    def __init__(self, cartas: list[Carta]):
        self._cartas = cartas

    def esta_vazio(self) -> bool:
        return len(self._cartas) == 0

    def baralhar(self):
        random.shuffle(self._cartas)

    def retira_cartas(self, num_cartas: int) -> list[Carta]:
        assert num_cartas <= len(self._cartas), "o baralho não tem cartas suficientes"
        return [self._cartas.pop() for _ in range(num_cartas)]

