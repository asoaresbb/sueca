import random

from carta import NAIPES, VALORES, Carta


class Baralho:
    def __init__(self, cartas: list[Carta] | None = None):
        # Sem cartas dadas, o baralho de 40 cartas da sueca (sem 8, 9 e 10).
        self._cartas = cartas if cartas is not None else [Carta(n, v) for n in NAIPES for v in VALORES]

    def esta_vazio(self) -> bool:
        return len(self._cartas) == 0

    def baralhar(self, aleatorio: random.Random | None = None):
        (aleatorio or random).shuffle(self._cartas)

    def retira_cartas(self, num_cartas: int) -> list[Carta]:
        assert num_cartas <= len(self._cartas), "o baralho não tem cartas suficientes"
        return [self._cartas.pop() for _ in range(num_cartas)]
