from sueca import Sueca
from jogador import Jogador
from baralho import Vaza

if __name__ == "__main__":
    jogo = Sueca()
    jogo.inicia()

    print("\nBaralho foi baralhado.")
    jogador1 = Jogador(nome="Joao", mao=jogo.distribui(10))
    jogador2 = Jogador(nome="Alice", mao=jogo.distribui(10))
    jogador3 = Jogador(nome="Mariana", mao=jogo.distribui(10))
    jogador4 = Jogador(nome="Bruno", mao=jogo.distribui(10))
    print("Baralho foi distribuído e jogadores ordenaram a mão.\n")
    print("Trunfo: " + jogo.trunfo)

    print("Eis as rondas:\n")

    i = 0
    while len(jogador1.mao):
        i=i+1
        print("-------------------------------")
        vaza: Vaza = {}
        vaza[jogador1] = jogador1.joga(jogo.trunfo, vaza)
        vaza[jogador2] = jogador2.joga(jogo.trunfo, vaza)
        vaza[jogador3] = jogador3.joga(jogo.trunfo, vaza)
        vaza[jogador4] = jogador4.joga(jogo.trunfo, vaza)
        print(f"Vaza {i}: {vaza}")
        jogo.regista_vaza(vaza)

    print("============================")
    print(jogo)
