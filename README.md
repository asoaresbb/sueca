# sueca

A simulation of sueca, the Portuguese trick-taking card game, in Python. Four computer players in two teams play a full hand, and the program prints every trick and the final score.

## The rules it follows

- A 40-card deck (no 8, 9 or 10). Card order, from lowest: 2, 3, 4, 5, 6, Q, J, K, 7, A.
- Points: ace 11, seven 10, king 4, jack 3, queen 2. The deck adds up to 120.
- Teams: players 1 and 3 against players 2 and 4. Each player gets 10 cards; the dealer's last card sets the trump suit.
- You must follow the suit led if you can. A trick goes to the highest trump, or, with no trump played, to the highest card of the suit led.
- 61 points or more wins; 60–60 is a draw.

The players use a simple strategy: win the trick with the cheapest card that does it, unless their partner is already winning; otherwise throw away their weakest card, keeping points and trumps.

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
