import random

SUITS = ["spades", "clubs", "diamonds", "hearts"]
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
        if not self._cards:
            self._cards = [Card(value, suit) for suit in SUITS for value in VALUES]
            self.shuffle()
        
        return self._cards.pop()
    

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

    def clear_hand(self):
        self._hand = []
        self._score = 0

class Game():
    def __init__(self):
        self.deck = Deck()
        self.player = Player(self.deck)
        self.dealer = Player(self.deck, is_dealer = True)
        self.is_player_turn = False
        self.is_game_over = False
        self.game_result = ""

    def start_game(self):
        self.deck = Deck()
        self.player.clear_hand()
        self.dealer.clear_hand()
        self.player._deck = self.deck
        self.dealer._deck = self.deck

        self.is_player_turn = True
        self.is_game_over = False
        self.game_result = ""

        self.player.hit()
        self.player.hit()
        self.dealer.hit()
        self.dealer.hit()

        self._check_for_blackjack()
    
    def player_stand(self):
        if self.is_game_over or not self.is_player_turn:
            return
        
        self.is_player_turn = False
        self._dealer_turn()
    
    def player_turn(self):
        if self.is_game_over or not self.is_player_turn:
            return
        
        self.player.hit()

        if self.player.score > 21:
            self.is_player_turn = False
            self.is_game_over = True
            self.game_result = "You busted. Dealer wins!"
        elif self.player.score == 21:
            self.player_stand()
        
    def _dealer_turn(self):
        if self.is_game_over:
            return

        while self.dealer.score < 17:
            self.dealer.hit()
        self._determine_winner()

    def _determine_winner(self):
        if self.is_game_over:
            return
        
        self.is_game_over = True
        self.is_player_turn = False

        if self.player.score > 21:
            self.game_result = "You busted. Dealer wins!"
        elif self.dealer.score > 21:
           self.game_result = "Dealer busted. You win!"
        elif self.dealer.score > self.player.score:
            self.game_result = "Dealer wins!"
        elif self.player.score > self.dealer.score:
            self.game_result = "Congratulations, you win!"
        else:
            self.game_result = "It is a tie!"

    def _check_for_blackjack(self):
        player_has_blackjack = self.player.score == 21 and len(self.player._hand) == 2
        dealer_has_blackjack = self.dealer.score == 21 and len(self.dealer._hand) == 2
        
        if player_has_blackjack or dealer_has_blackjack:
            self.is_game_over = True
            self.is_player_turn = False
            
            if player_has_blackjack and dealer_has_blackjack:
                self.game_result = "It is a tie!"
            elif player_has_blackjack:
                self.game_result = "Congratulations, you win!"
            else:
                self.game_result = "Dealer wins!"
                
            return True
        return False