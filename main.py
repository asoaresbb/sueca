from sueca import Sueca
from jogador import Jogador

if __name__ == "__main__":
    jogo = Sueca()
    jogo.inicia()

    print("\nBaralho foi baralhado.")
    jogador1 = Jogador(nome="Jogador 1", mao=jogo.distribuir(10))
    print(jogador1)
    jogador2 = Jogador(nome="Jogador 2", mao=jogo.distribuir(10))
    print(jogador2)
    jogador3 = Jogador(nome="Jogador 3", mao=jogo.distribuir(10))
    print(jogador3)
    jogador4 = Jogador(nome="Jogador 4", mao=jogo.distribuir(10))
    print(jogador4)
    print("Baralho foi distribuído e jogadores ordenaram a mão\n")

    print("\nEis as rondas:\n")

    while len(jogador1.mao):
        print("-------------------------------")
        vaza: Vaza = map()
        vaza[jogador1] = jogador1.joga(jogo._trunfo, vaza)
        vaza[jogador2] = jogador2.joga(jogo._trunfo, vaza)
        vaza[jogador3] = jogador3.joga(jogo._trunfo, vaza)
        vaza[jogador4] = jogador4.joga(jogo._trunfo, vaza)
        print(f"Ronda: {vaza}")
        vencedor_da_vaza = jogo.obter_vencedor(vaza)



    print("\nTrunfo: " + jogo._trunfo)

