from dataclasses import dataclass

from carta import Carta
from jogo import Jogo
from vaza import Vaza

@dataclass
class Jogador:
    nome: str
    mao: list[Carta]

    def ordenar_mao(self):
        Jogo.ordena(self.mao)

    def joga(self, trunfo: str, vaza: Vaza) -> Carta:
        assert len(self.mao) > 0, "não tenho mais cartas"
        return self.mao.pop()

