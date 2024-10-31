from collections import defaultdict

from baralho import Baralho
from carta import Carta
from jogador import Jogador
from baralho import Vaza


class Sueca:
    trunfo: str
    _baralho: Baralho
    _pontos: dict[Jogador, int] = defaultdict(int)

    def inicia(self):
        cartas = []
        for naipe in _naipes:
            for valor in _valores:
                cartas.append(Carta(naipe, valor))
        self._baralho = Baralho(cartas)
        self._baralho.baralhar()

    @staticmethod
    def ordena(cartas: list[Carta]):
        cartas.sort(key=lambda carta: _naipes.index(carta.naipe) * 10 + Sueca._obtem_valor_carta(carta))

    def distribui(self, num_cartas: int) -> list[Carta]:
        distribuicao = self._baralho.retira_cartas(num_cartas)
        if self._baralho.esta_vazio():
            self.trunfo = distribuicao[-1].naipe
        Sueca.ordena(distribuicao)
        return distribuicao

    def regista_vaza(self, vaza: Vaza):
        valor_carta = -1
        jogador_vencedor = None
        for (jog, carta) in vaza.items():
            if Sueca._obtem_valor_carta(carta) > valor_carta:
                valor_carta = Sueca._obtem_valor_carta(carta)
                jogador_vencedor = jog
        self._pontos[jogador_vencedor] += Sueca._obtem_pontos_vaza(vaza)

    @staticmethod
    def _obtem_valor_carta(carta: Carta) -> int:
        return _valores.index(carta.valor)

    @staticmethod
    def _obtem_pontos_vaza(vaza: Vaza) -> int:
        soma = 0
        for carta in vaza.values():
            soma += Sueca._obtem_valor_carta(carta)
        return soma

    def __str__(self) -> str:
        jogadores_ordenados = sorted(self._pontos.items(), key=lambda item: item[1], reverse=True)
        vencedor, _ = jogadores_ordenados[0]
        jogadores_pontos = [
            f"{jogador}: {pontos} pontos {'🏆' if jogador == vencedor else ''}"
            for jogador, pontos in jogadores_ordenados
        ]
        return "\n".join(jogadores_pontos)


_naipes = ["♥", "♠", "♦", "♣"]
_valores = ["2", "3", "4", "5", "6", "7", "V", "D", "R", "A"]


