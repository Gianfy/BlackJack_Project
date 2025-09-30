# This script is a simple simulation of BlackJack CLI.
# It will use just 1 deck and it will be "no hole card game", it's means that all card's dealer
# will be face-up. 
# RULES:
# Max value is 21.
# BlackJack = 21 with just 2 cards
# Players and Dealer lose if exceede 21
#  
import random


# This is the Dealer
# He controls the deck
class Dealer:
    def __init__(self, deck):
        self.deck = deck  # object deck 
        self.cards = {} # cards dealer deale all players including him self
    
    def deale_cards(self, numbers_of_players):
        # dare una carta a se stesso e ad ogni giocatore
        


# This is a player Player
class Player:
    def __init__(self, name):
        self.name = name
        # Cards he retrives from dealer
        self.cards = {}

    def get_name(self):
        return self.name

# This is standard 52 card deck
class Deck:
    seed = ['Clubs', 'Diamonds', 'Hearts', 'Spades']
    cards = range(2, 14)
    deck = {}

    def __init__(self):
        for s in self.seed:
            self.deck[s] = self.cards

# This object rapresents the TABLE and the Game.
class Game:
    round = 0
    # The game stops if dealer arrive to 17 o more 
    limit_stop_points = 17
    def __init__(self):
        # Print Greetings at start of script
        print("Welcome to BlackJack Table!")
        print()
        self.num_players = self.how_many_players()
        self.names_players = self.enter_names_players(self.num_players)
        self.deck = Deck()
        self.dealer = Dealer(self.deck)

    # Method for retrives number of players
    def how_many_players(self):
        # Ask user how many players are going to play
        while True:
            players = input("How many players are going to play?: ")
            if players.isdigit():
                return int(players)
                break
    
    def enter_names_players(self, num_players):
        # List of Player Objects
        names = []
        for p in range(num_players):
            name = input("Insert player{}'s name: ".format(str(p+1)))
            names.append(Player(name))
        return names

    def start_game(self):
        pass




start = Game()


