import random

from baralho import Baralho
from jogador import Jogador, Vaza, vencedor


class Sueca:
    """Um jogo de sueca a quatro, em duas equipas: os jogadores 1 e 3 contra os 2 e 4.
    Ganha a equipa com mais de 60 dos 120 pontos; 60 a 60 é empate."""

    def __init__(self, nomes: list[str], aleatorio: random.Random | None = None):
        assert len(nomes) == 4, "a sueca joga-se a quatro"
        self.jogadores = [Jogador(nome) for nome in nomes]
        self.equipas = [(self.jogadores[0], self.jogadores[2]), (self.jogadores[1], self.jogadores[3])]
        self.pontos = [0, 0]
        self.vazas: list[tuple[Vaza, Jogador]] = []
        self._aleatorio = aleatorio or random.Random()
        self.trunfo = ""

    def distribui(self):
        """Dez cartas a cada um. O trunfo é o naipe da última carta, a que fica para o último."""
        baralho = Baralho()
        baralho.baralhar(self._aleatorio)
        for jogador in self.jogadores:
            cartas = baralho.retira_cartas(10)
            if baralho.esta_vazio():
                self.trunfo = cartas[-1].naipe
            jogador.recebe(cartas)

    def equipa_de(self, jogador: Jogador) -> int:
        return 0 if jogador in self.equipas[0] else 1

    def joga_vaza(self, primeiro: Jogador) -> Jogador:
        """Cada um joga uma carta, a começar em primeiro e pela ordem da mesa. Devolve quem ganhou."""
        inicio = self.jogadores.index(primeiro)
        vaza: Vaza = []
        for i in range(4):
            jogador = self.jogadores[(inicio + i) % 4]
            vaza.append((jogador, jogador.joga(self.trunfo, vaza)))
        ganhou, _ = vencedor(vaza, self.trunfo)
        self.pontos[self.equipa_de(ganhou)] += sum(carta.pontos for _, carta in vaza)
        self.vazas.append((vaza, ganhou))
        return ganhou

    def joga(self):
        """O jogo inteiro: dez vazas, e quem ganha uma vaza abre a seguinte."""
        self.distribui()
        primeiro = self.jogadores[0]
        for _ in range(10):
            primeiro = self.joga_vaza(primeiro)

    def resultado(self) -> str:
        a, b = self.pontos
        if a == b:
            return "Empate, 60 a 60."
        equipa = self.equipas[0] if a > b else self.equipas[1]
        return f"Ganham {equipa[0]} e {equipa[1]}, {max(a, b)} a {min(a, b)}."
