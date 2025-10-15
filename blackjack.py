import random
import os
import time

SUITS = ["Spades", "Clubs", "Diamonds", "Hearts"]
VALUES = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King", "Ace"]

class Card():
    SCORE_MAP = {"Jack": 10, "Queen": 10, "King": 10, "Ace": 11}

    def __init__(self, value, suit):
        self.value = value
        self.suit = suit
        if self.value in self.SCORE_MAP:
            self.score = self.SCORE_MAP[self.value]
        else:
            self.score = int(self.value)

    def __repr__(self):
        return f"{self.value} of {self.suit}"

class Deck():
    def __init__(self):
        self._cards = [Card(value, suit) for suit in SUITS for value in VALUES]
        self.shuffle()

    def shuffle(self):
        random.shuffle(self._cards)

    def deal_card(self):
        if self._cards:
            return self._cards.pop()
        return None
    

class Player():
    def __init__(self, deck, is_dealer=False):
        self._hand = []
        self.is_dealer = is_dealer
        self._deck = deck
        self._score = 0

    @property
    def score(self):
        return self._score
    
    def hit(self):
        new_card = self._deck.deal_card()
        if new_card:
            self._hand.append(new_card)
        self._calculate_score()

    def _calculate_score(self):
        self._score = sum(card.score for card in self._hand)
        ace_count = sum(1 for card in self._hand if card.value == "Ace")

        while self._score > 21 and ace_count > 0:
            self._score -= 10
            ace_count -= 1

    def show_hand(self, reveal_first_card = False):
        if self.is_dealer and not reveal_first_card:
            return ["1. [Hidden Card]", f"2. {self._hand[1]}"]
        else:
            lines = [f"{i+1}. {card}" for i, card in enumerate(self._hand)]
            lines.append(f"Total score: {self._score}")
            return lines

class Game():
    def __init__(self):
        self.deck = Deck()
        self.player = Player(self.deck)
        self.dealer = Player(self.deck, is_dealer = True)

    def _clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def _display_table(self, reveal_first_card=False):
        self._clear_screen()
        print("┌──────────────────── BLACKJACK ────────────────────┐")
        print(f"│ {'Player\'s Hand:':<50}│")
        for line in self.player.show_hand(True):
            print(f"│ {line:<50}│")
        print("├───────────────────────────────────────────────────┤")
        print(f"│ {'Dealer\'s Hand:':<50}│")
        for line in self.dealer.show_hand(reveal_first_card):
            print(f"│ {line:<50}│")
        print("└───────────────────────────────────────────────────┘")

    def _player_turn(self):
        while self.player.score < 21:
            choice = input("Do you want to 'stand' or to 'hit'?").lower()
            if choice == "hit":
                self.player.hit()
                self._display_table()
            elif choice == "stand":
                break
            else:
                print("Invalid input. Please enter 'stand' or 'hit'.")
        
    def _dealer_turn(self):
        self._display_table(reveal_first_card=True)
        while self.dealer.score < 17:
            print("Dealer hits...")
            time.sleep(1.5)
            self.dealer.hit()
            self._display_table(reveal_first_card=True)

    def _determine_winner(self):
        if self.player.score > 21:
            print("You busted. Dealer wins!")
        elif self.dealer.score > 21:
            print("Dealer busted. You win!")
        elif self.dealer.score > self.player.score:
            print("Dealer wins!")
        elif self.player.score > self.dealer.score:
            print("Congratulations, you win!")
        else:
            print("It is a tie!")

    def _check_for_blackjack(self):
        player_has_blackjack = self.player.score == 21
        dealer_has_blackjack = self.dealer.score == 21
        
        if player_has_blackjack or dealer_has_blackjack:
            if player_has_blackjack and dealer_has_blackjack:
                print("It is a tie!")
            elif player_has_blackjack:
                print("Congratulations, you win!")
            else:
                print("Dealer wins!")
            return True
        return False

    def play(self):
        self.player.hit()
        self.player.hit()
        self.dealer.hit()
        self.dealer.hit()

        self._display_table()
        game_over = self._check_for_blackjack()
        if game_over:
            return

        self._player_turn()         
        if self.player.score <= 21:
            self._dealer_turn()

        self._determine_winner()
        

if __name__ == "__main__":
    while True:
        game = Game()
        game.play()

        again = input("Do you want to play another round? (yes/no):").lower()
        if again != 'yes':
            break
