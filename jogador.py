from dataclasses import dataclass

from carta import Carta

@dataclass
class Jogador:
    nome: str
    mao: list[Carta]

    def joga(self, trunfo: str, vaza: 'Vaza') -> Carta:
        assert len(self.mao) > 0, "não tenho mais cartas"
        return self.mao.pop()

    def __hash__(self) -> str:
        return hash(self.nome)

    def __repr__(self) -> str:
        return self.nome
