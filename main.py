from sueca import Sueca

if __name__ == "__main__":
    jogo = Sueca(["João", "Alice", "Mariana", "Bruno"])
    jogo.joga()

    print("Equipas: João e Mariana contra Alice e Bruno.")
    print(f"Trunfo: {jogo.trunfo}\n")
    for i, (vaza, ganhou) in enumerate(jogo.vazas, start=1):
        jogadas = ", ".join(f"{jogador} {carta}" for jogador, carta in vaza)
        pontos = sum(carta.pontos for _, carta in vaza)
        print(f"Vaza {i:2}: {jogadas}  ->  {ganhou} ({pontos} pontos)")

    print("\n" + "=" * 40)
    print(f"João e Mariana: {jogo.pontos[0]} pontos")
    print(f"Alice e Bruno:  {jogo.pontos[1]} pontos")
    print(jogo.resultado())
