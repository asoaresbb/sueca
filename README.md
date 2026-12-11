# sueca

A simulation of sueca, the Portuguese trick-taking card game, in Python. Four computer players in two teams play a full hand, and the program prints every trick and the final score.

## The rules it follows

- A 40-card deck (no 8, 9 or 10). Card order, from lowest: 2, 3, 4, 5, 6, Q, J, K, 7, A.
- Points: ace 11, seven 10, king 4, jack 3, queen 2. The deck adds up to 120.
- Teams: players 1 and 3 against players 2 and 4. Each player gets 10 cards; the dealer's last card sets the trump suit.
- You must follow the suit led if you can. A trick goes to the highest trump, or, with no trump played, to the highest card of the suit led.
- 61 points or more wins; 60–60 is a draw.

The players use a simple strategy: win the trick with the cheapest card that does it, unless their partner is already winning; otherwise throw away their weakest card, keeping points and trumps.

## Example

A full game, ten tricks, as the program prints it:

```text
Equipas: João e Mariana contra Alice e Bruno.
Trunfo: ♠

Vaza  1: João A♥, Alice 2♥, Mariana 6♥, Bruno 4♥  ->  João (11 pontos)
Vaza  2: João V♥, Alice 3♥, Mariana D♥, Bruno R♥  ->  Bruno (9 pontos)
Vaza  3: Bruno 7♥, João 4♠, Alice A♠, Mariana 2♦  ->  Alice (21 pontos)
Vaza  4: Alice A♦, Mariana 4♦, Bruno 3♦, João 5♦  ->  Alice (11 pontos)
Vaza  5: Alice A♣, Mariana 4♣, Bruno 3♣, João 5♣  ->  Alice (11 pontos)
Vaza  6: Alice R♦, Mariana 7♦, Bruno 2♠, João V♦  ->  Bruno (17 pontos)
Vaza  7: Bruno 7♣, João V♣, Alice 2♣, Mariana 3♠  ->  Mariana (13 pontos)
Vaza  8: Mariana 6♦, Bruno 7♠, João 5♠, Alice D♦  ->  Bruno (12 pontos)
Vaza  9: Bruno D♣, João D♠, Alice 6♣, Mariana 6♠  ->  João (4 pontos)
Vaza 10: João V♠, Alice R♣, Mariana R♠, Bruno 5♥  ->  Mariana (11 pontos)

========================================
João e Mariana: 39 pontos
Alice e Bruno:  81 pontos
Ganham Alice e Bruno, 81 a 39.
```

## Running

Python 3.10 or newer, with no dependencies.

```sh
python3 main.py
python3 -m unittest test_sueca.py
```

The game's output is in Portuguese.

## Structure

| File | What it does |
| --- | --- |
| `carta.py` | A card: suit, value, strength and points |
| `baralho.py` | The 40-card deck and shuffling |
| `jogador.py` | A player: which cards are legal, which to play, who wins a trick |
| `sueca.py` | A game: dealing, the tricks and the result |
| `main.py` | Plays one game and prints it |
| `test_sueca.py` | Tests for the rules |

## Context

Personal project, started in October 2024 and reworked in December 2026 to follow the real rules, with tests.

## Licence

MIT.
