import random
import unittest

from carta import Carta
from jogador import Jogador, vencedor
from sueca import Sueca


class TestRegras(unittest.TestCase):
    def test_o_baralho_soma_120_pontos(self):
        jogo = Sueca(["A", "B", "C", "D"], random.Random(1))
        jogo.distribui()
        self.assertEqual(sum(c.pontos for j in jogo.jogadores for c in j.mao), 120)

    def test_o_trunfo_ganha_ao_naipe_pedido(self):
        a, b = Jogador("a"), Jogador("b")
        vaza = [(a, Carta("♥", "A")), (b, Carta("♠", "2"))]
        self.assertIs(vencedor(vaza, "♠")[0], b)

    def test_sem_trunfo_ganha_a_mais_alta_do_naipe_pedido(self):
        a, b = Jogador("a"), Jogador("b")
        vaza = [(a, Carta("♥", "R")), (b, Carta("♦", "A"))]
        self.assertIs(vencedor(vaza, "♣")[0], a)

    def test_quem_tem_o_naipe_pedido_tem_de_assistir(self):
        j = Jogador("j")
        j.recebe([Carta("♥", "2"), Carta("♠", "A")])
        vaza = [(Jogador("x"), Carta("♥", "R"))]
        self.assertEqual(j.cartas_validas(vaza), [Carta("♥", "2")])

    def test_um_jogo_inteiro_reparte_os_120_pontos(self):
        for semente in range(50):
            jogo = Sueca(["A", "B", "C", "D"], random.Random(semente))
            jogo.joga()
            self.assertEqual(sum(jogo.pontos), 120)
            self.assertEqual(len(jogo.vazas), 10)
            self.assertTrue(all(not j.mao for j in jogo.jogadores))


if __name__ == "__main__":
    unittest.main()
