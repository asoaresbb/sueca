from dataclasses import dataclass, field

from carta import NAIPES, Carta

# Uma vaza: as cartas jogadas, pela ordem em que foram jogadas.
Vaza = list[tuple["Jogador", Carta]]


@dataclass(eq=False)
class Jogador:
    nome: str
    mao: list[Carta] = field(default_factory=list)

    def recebe(self, cartas: list[Carta]):
        self.mao = sorted(cartas, key=lambda c: (NAIPES.index(c.naipe), c.forca))

    def cartas_validas(self, vaza: Vaza) -> list[Carta]:
        """É obrigatório assistir: quem tem cartas do naipe pedido tem de jogar uma delas."""
        if not vaza:
            return list(self.mao)
        naipe_pedido = vaza[0][1].naipe
        do_naipe = [c for c in self.mao if c.naipe == naipe_pedido]
        return do_naipe or list(self.mao)

    def joga(self, trunfo: str, vaza: Vaza) -> Carta:
        """Uma estratégia simples: ganhar a vaza com a carta mais barata que a ganhe; se nenhuma
        ganha, deitar fora a carta mais fraca, guardando os pontos e os trunfos."""
        assert self.mao, "não tenho mais cartas"
        validas = self.cartas_validas(vaza)
        if vaza:
            vencedoras = [c for c in validas if vence(c, vaza, trunfo)]
            # Se o parceiro (dois lugares atrás) já está a ganhar, não vale a pena gastar.
            parceiro_ganha = len(vaza) >= 2 and vencedor(vaza, trunfo)[0] is vaza[-2][0]
            if vencedoras and not parceiro_ganha:
                escolha = min(vencedoras, key=lambda c: (c.naipe == trunfo, c.forca))
            else:
                escolha = min(validas, key=lambda c: (c.naipe == trunfo, c.pontos, c.forca))
        else:
            # A abrir: a carta mais forte que não seja trunfo, para tentar levar a vaza.
            sem_trunfo = [c for c in validas if c.naipe != trunfo] or validas
            escolha = max(sem_trunfo, key=lambda c: c.forca)
        self.mao.remove(escolha)
        return escolha

    def __repr__(self) -> str:
        return self.nome


def vencedor(vaza: Vaza, trunfo: str) -> tuple[Jogador, Carta]:
    """Ganha o trunfo mais alto; sem trunfos, a carta mais alta do naipe pedido."""
    naipe_pedido = vaza[0][1].naipe

    def chave(jogada):
        carta = jogada[1]
        return (carta.naipe == trunfo, carta.naipe == naipe_pedido, carta.forca)

    return max(vaza, key=chave)


def vence(carta: Carta, vaza: Vaza, trunfo: str) -> bool:
    """Se jogar esta carta agora, fica a ganhar a vaza?"""
    return vencedor(vaza + [(None, carta)], trunfo)[1] == carta
