from jogo import Jogo
from vaza import Vaza
from jogador import Jogador

if __name__ == "__main__":
    baralho1 = Jogo()
    baralho1.baralhar()

    print("\nBaralho foi baralhado.")
    print("Baralho foi distribuído e jogadores ordenaram a mão:\n")

    jogador1 = Jogador(nome="Jogador 1", mao=baralho1.distribuir(10))
    jogador1.ordenar_mao()
    print(jogador1)
    jogador2 = Jogador(nome="Jogador 2", mao=baralho1.distribuir(10))
    jogador2.ordenar_mao()
    print(jogador2)
    jogador3 = Jogador(nome="Jogador 3", mao=baralho1.distribuir(10))
    jogador3.ordenar_mao()
    print(jogador3)
    jogador4 = Jogador(nome="Jogador 4", mao=baralho1.distribuir(10))
    jogador4.ordenar_mao()
    print(jogador4)

    print("\nEis as rondas:\n")

    while len(jogador1.mao):
        print("-------------------------------")
        vaza = Vaza()
        carta_jogada1 = jogador1.joga(baralho1._trunfo, vaza)
        vaza.adiciona_carta(carta_jogada1)
        carta_jogada2 = jogador2.joga(baralho1._trunfo, vaza)
        vaza.adiciona_carta(carta_jogada2)
        carta_jogada3 = jogador3.joga(baralho1._trunfo, vaza)
        vaza.adiciona_carta(carta_jogada3)
        carta_jogada4 = jogador4.joga(baralho1._trunfo, vaza)
        vaza.adiciona_carta(carta_jogada4)
        print(f"Ronda: {vaza}")
        vencedor_da_vaza = vaza.obter_vencedor()



    print("\nTrunfo: " + baralho1._trunfo)

