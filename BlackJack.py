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
    
    def deale(self):
        pass


# This is a player Player
class Player:
    def __init__(self, name):
        self.name = name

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


# Print Greetings at start of script
print("Welcome to BlackJack Table!")
print()

# Ask user how many players are going to play
while True:
    players = input("How many players are going to play?: ")
    if players.isdigit():
        players = int(players)
        break

# List of Player Objects
names = []
for p in range(players):
    name = input("Insert player{}'s name: ".format(str(p+1)))
    names.append(Player(name))






