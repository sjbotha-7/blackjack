"""Command-line Blackjack with a house-rules dealer.

Rules:
- One 52-card deck, reshuffled every round.
- Aces count as 11 unless that would bust the hand, then 1.
- The player can hit or stand. A player who busts loses immediately.
- The dealer hits until reaching 17 or more, then stands.
- Higher total wins; equal totals are a push (tie).
- A two-card 21 is a blackjack and beats any other 21.
"""

import random

SUITS = ["Hearts", "Diamonds", "Clubs", "Spades"]
RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
DEALER_STANDS_ON = 17


class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def value(self):
        """Base value of the card. Aces start at 11; Hand adjusts them."""
        if self.rank in ("J", "Q", "K"):
            return 10
        if self.rank == "A":
            return 11
        return int(self.rank)

    def __str__(self):
        return f"{self.rank} of {self.suit}"


class Deck:
    def __init__(self, rng=None):
        self.rng = rng or random.Random()
        self.cards = [Card(rank, suit) for suit in SUITS for rank in RANKS]
        self.shuffle()

    def shuffle(self):
        self.rng.shuffle(self.cards)

    def deal(self):
        if not self.cards:
            raise ValueError("The deck is empty")
        return self.cards.pop()


class Hand:
    def __init__(self, cards=None):
        self.cards = list(cards) if cards else []

    def add(self, card):
        self.cards.append(card)

    def total(self):
        """Best total: count each ace as 1 instead of 11 while the hand would bust."""
        total = sum(card.value() for card in self.cards)
        aces_as_eleven = sum(1 for card in self.cards if card.rank == "A")
        while total > 21 and aces_as_eleven > 0:
            total -= 10
            aces_as_eleven -= 1
        return total

    def is_bust(self):
        return self.total() > 21

    def is_blackjack(self):
        return len(self.cards) == 2 and self.total() == 21

    def __str__(self):
        return ", ".join(str(card) for card in self.cards) + f"  (total {self.total()})"


def dealer_play(hand, deck):
    """House rules: hit until the total is at least 17."""
    while hand.total() < DEALER_STANDS_ON:
        hand.add(deck.deal())
    return hand


def outcome(player, dealer):
    """Return 'win', 'lose' or 'push' from the player's point of view."""
    if player.is_bust():
        return "lose"
    if dealer.is_bust():
        return "win"
    if player.is_blackjack() and not dealer.is_blackjack():
        return "win"
    if dealer.is_blackjack() and not player.is_blackjack():
        return "lose"
    if player.total() > dealer.total():
        return "win"
    if player.total() < dealer.total():
        return "lose"
    return "push"


def ask_hit_or_stand():
    while True:
        choice = input("Hit or stand? [h/s] ").strip().lower()
        if choice in ("h", "s"):
            return choice
        print("Please type h or s.")


def play_round(deck):
    player = Hand([deck.deal(), deck.deal()])
    dealer = Hand([deck.deal(), deck.deal()])

    print(f"\nDealer shows: {dealer.cards[0]}")
    print(f"Your hand: {player}")

    while not player.is_blackjack() and not player.is_bust():
        if ask_hit_or_stand() == "s":
            break
        player.add(deck.deal())
        print(f"Your hand: {player}")

    if not player.is_bust():
        dealer_play(dealer, deck)
    print(f"Dealer's hand: {dealer}")

    result = outcome(player, dealer)
    messages = {"win": "You win!", "lose": "You lose.", "push": "Push, it's a tie."}
    print(messages[result])
    return result


def main():
    score = {"win": 0, "lose": 0, "push": 0}
    print("Blackjack: dealer stands on 17.")
    while True:
        result = play_round(Deck())
        score[result] += 1
        print(f"Wins {score['win']}  Losses {score['lose']}  Pushes {score['push']}")
        if input("Play again? [y/n] ").strip().lower() != "y":
            break


if __name__ == "__main__":
    main()
