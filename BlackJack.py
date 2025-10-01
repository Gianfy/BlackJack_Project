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
        self.score = 0

    def get_score(self):
        return self.score

    def update_score(self):
        pass

    def deale_cards(self, numbers_of_players, pl):
        # dare una carta a se stesso e ad ogni giocatore
        pass

# This is a player Player
class Player:
    def __init__(self, name):
        self.name = name
        # Cards he retrives from dealer
        self.cards = {}
        self.score = 0

    def get_name(self):
        return self.name
    
    def get_score(self):
        return self.score

    def update_score(self):
        pass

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

    def __init__(self):
        # Print Greetings at start of script
        print("Welcome to BlackJack Table!")
        print()

        # Numbers of Players. Dealer not included
        self.num_players = self.how_many_players() 
        # List Player Objects
        self.names_players = self.enter_names_players(self.num_players) 
        # Deck Object on the Table
        self.deck = Deck() 
        # Dealer Object on the Table
        self.dealer = Dealer(self.deck) 


    # Method for retrives number of players
    def how_many_players(self):
        # Ask user how many players are going to play
        while True:
            players = input("How many players are going to play?: ")
            if players.isdigit():
                return int(players)
    
    
    def enter_names_players(self, num_players):
        # List of Player Objects
        names = []
        for p in range(num_players):
            name = input("Insert player{}'s name: ".format(str(p+1)))
            names.append(Player(name))
        return names

    def score_player(self):
        pass
    
    # Questa funzione fa partire tutto il loop del gioco.
    # Il loop gestisce la variabile di classe round e si chiuderá quando
    # il dealer raggiunge uno score di 17 o piú.
    # 1. Dealer da le prime due mani di carte
    # 2. Calcolare i punteggi
    # 3. Scelte dei giocatori su cosa fare
    # 4. Dealer da la mano successiva
    # 3 e 4 si ripetono fino a conclusione del while
    def start_game(self):
        while self.dealer.get_score() < 17:
            




start = Game()


