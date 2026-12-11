from dataclasses import dataclass

# Ordem de força na sueca, da mais fraca para a mais forte: a Dama vale menos que o Valete.
VALORES = ["2", "3", "4", "5", "6", "D", "V", "R", "7", "A"]
NAIPES = ["♥", "♠", "♦", "♣"]

# Pontos de cada carta: Ás 11, Sete 10, Rei 4, Valete 3, Dama 2. O baralho soma 120.
PONTOS = {"A": 11, "7": 10, "R": 4, "V": 3, "D": 2}


@dataclass(frozen=True)
class Carta:
    naipe: str
    valor: str

    @property
    def forca(self) -> int:
        return VALORES.index(self.valor)

    @property
    def pontos(self) -> int:
        return PONTOS.get(self.valor, 0)

    def __repr__(self) -> str:
        return f"{self.valor}{self.naipe}"
