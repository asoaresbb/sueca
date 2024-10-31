from carta import Carta
from vaza import Vaza

import random

class Jogo:
    _cartas: list[Carta]
    _trunfo: str

    def __init__(self):
        self._cartas = []
        for naipe in _naipes:
            for valor in _valores:
                self._cartas.append(Carta(naipe, valor))

    @staticmethod
    def ordena(cartas: list[Carta]):
        cartas.sort(key=lambda carta: _naipes.index(carta.naipe) * 10 + _valores.index(carta.valor))

    def baralhar(self):
        random.shuffle(self._cartas)

    def distribuir(self, num_cartas: int) -> list[Carta]:
        assert num_cartas <= len(self._cartas), "o baralho não tem cartas suficientes"
        distribuicao = [self._cartas.pop() for _ in range(num_cartas)]
        if len(self._cartas) == 0:
            self._trunfo = distribuicao[-1].naipe
        return distribuicao

    @staticmethod
    def obter_vencedor(vaza: Vaza) -> 'Jogador':
        ...

    def __str__(self):
        return self._cartas.__str__()

_naipes = ["♥", "♠", "♦", "♣"]
_valores = ["2", "3", "4", "5", "6", "7", "V", "D", "R", "A"]