# Blackjack

A command-line Blackjack game in Python with a house-rules dealer and unit tests.

## Features

- 52-card deck, shuffled every round
- Hit or stand, with bust detection
- Aces count as 11, or 1 when 11 would bust the hand
- Dealer draws until reaching 17, then stands
- Natural blackjack (two-card 21) beats any other 21
- Win, loss and push results, with a running score
- Built from three classes: `Card`, `Deck` and `Hand`

## How to run

Requires Python 3. No other packages.

```bash
python3 blackjack.py
```

Type `h` to hit or `s` to stand.

## Tests

```bash
python3 -m unittest test_blackjack
```

The 14 tests cover hand totals and ace handling, deck size, the dealer's stand-on-17 rule and every game outcome.

## Example

```
Dealer shows: 2 of Clubs
Your hand: 9 of Hearts, 5 of Spades  (total 14)
Hit or stand? [h/s] h
Your hand: 9 of Hearts, 5 of Spades, 6 of Spades  (total 20)
Hit or stand? [h/s] s
Dealer's hand: 2 of Clubs, 9 of Clubs, 8 of Clubs  (total 19)
You win!
```

## History

Original version built Mar. 2026 (code lost). Rebuilt Dec. 2026 with AI assistance. 

## Ideas for next steps

- Betting with a player balance
- Splitting pairs and doubling down
- A multi-deck shoe
