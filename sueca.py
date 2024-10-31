from baralho import Baralho
from carta import Carta
from jogador import Jogador
from baralho import Vaza


class Sueca:
    _baralho: Baralho
    _trunfo: str

    def inicia(self):
        cartas = []
        for naipe in _naipes:
            for valor in _valores:
                cartas.append(Carta(naipe, valor))
        self._baralho = Baralho(cartas)
        self._baralho.baralhar()

    @staticmethod
    def ordena(cartas: list[Carta]):
        cartas.sort(key=lambda carta: _naipes.index(carta.naipe) * 10 + _obtem_valor_carta(carta))

    def distribui(self, num_cartas: int) -> list[Carta]:
        distribuicao = self._baralho.retira_cartas(num_cartas)
        if self._baralho.esta_vazio():
            self._trunfo = distribuicao[-1].naipe
        Sueca.ordena(distribuicao)
        return distribuicao

    def obtem_vencedor(self, vaza: Vaza) -> Jogador:
        carta_gravada = -1
        jogador_vencedor = None
        for (jog, carta) in vaza.items():
            if _obtem_valor_carta(carta) > carta_gravada:
                carta_gravada = _obtem_valor_carta(carta)
                jogador_vencedor = jog
        return jogador_vencedor

    def __str__(self):
        return str(self._baralho)


_naipes = ["♥", "♠", "♦", "♣"]
_valores = ["2", "3", "4", "5", "6", "7", "V", "D", "R", "A"]


def _obtem_valor_carta(carta: Carta) -> int:
    return _valores.index(carta.valor)
