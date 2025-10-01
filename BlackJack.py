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
        self.cards = [] # cards owned from dealer 
        self.score = 0

    def get_score(self):
        return self.score

    def get_cards(self):
        return self.cards

    def update_score(self, new_score):
        self.score += new_score

    # This method deale one card to dealer first and after to all players 
    # and modify list of owned cards by all tplayers and dealer
    def deale_first_two_hands_cards(self, number_of_players, list_player_objs):
        
        for _ in range(2):
            # Here check if cards on the deck are enough for hole table
            if (self.deck.len_deck() - (number_of_players + 1)) > 0:
                # card for dealer
                self.cards.append(self.deck.get_card())
                # cards for all players
                for player in range(number_of_players):
                    card = self.deck.get_card()
                    # Add card to any player obj
                    list_player_objs[player].add_card(card)
            else:
                print("Deck is empty, take up new deck please.") 
            


# This is a player Player
class Player:
    def __init__(self, name):
        self.name = name
        # List of touples that describe Cards player retrives from dealer
        self.cards = []
        self.score = 0

    def get_name(self):
        return self.name

    def get_cards(self):
        return self.cards
    
    def add_card(self, new_card):
        self.cards.append(new_card)

    def get_score(self):
        return self.score

    def update_score(self, new_score):
        self.score += new_score


# This is standard 52 card deck
class Deck:
    seeds = ['Clubs', 'Diamonds', 'Hearts', 'Spades']
    cards = range(1, 14)
    
    def __init__(self):
        self.deck_cards = []
        for card in self.cards:
            for seed in self.seeds:
                self.deck_cards.append((card, seed))

    # Shuffle the deck
    def shuffle_deck(self, times):
        deck_shuffle = []
        # Pop from deck_card a random tuple and append it to new deck
        # Any repetition deck_cards reduce it self by pop method    
        while len(self.deck_cards) > 0:
            index = random.randint(0, len(self.deck_cards) - 1)
            deck_shuffle.append(self.deck_cards.pop(index))
        
        # Change the original deck
        self.deck_cards = deck_shuffle[:]

    def get_deck(self):
        return self.deck_cards

    def len_deck(self):
        return len(self.deck_cards)
    
    # Get the first card from the deck
    def get_card(self):
        # Check if deck is empty otherwise return -1
        if len(self.deck_cards) > 0:
            return self.deck_cards.pop(0)
        else:
            return -1


# This object rapresents the TABLE and the Game.
class Game:
    round = 0
    score = {}
    def __init__(self):
        # Print Greetings at start of script
        print("Welcome to BlackJack Table!")
        print()

        # Numbers of Players. Dealer not included
        self.num_players = self.how_many_players() 
        # Create List of Player Objects
        self.names_players = self.enter_names_players(self.num_players) 
        # Create Deck Object on the Table and shuffle it
        self.deck = Deck()
        self.deck.shuffle_deck(3)
        # Create Dealer Object on the Table
        self.dealer = Dealer(self.deck) 

    def get_score(self):
        return self.score


    # Method return number of players after asked to the user(s) 
    def how_many_players(self):
        # Ask user how many players are going to play
        while True:
            players = input("How many players are going to play?: ")
            if players.isdigit():
                return int(players)
    
    # Method return list of players's names after asked to the user(s)
    def enter_names_players(self, num_players):
        # Empty List of Player Objects
        names = []
        for p in range(num_players):
            name = input("Insert player{}'s name: ".format(str(p+1)))
            names.append(Player(name))
        return names

    # Check if someone have BlackJack.
    # Return True or False
    def is_BlackJack(self, score):
        if score == 21:
            return True
        return False

    def compute_score(self, cards):
        score = 0
        for card in cards:
            if card[0] == 11 or card[0] == 12 or card[0] == 13:
                score += 10
            elif card[0] == 1:
                score += 11
            else:
                score += 1
        return score

    # Questa funzione fa partire tutto il loop del gioco.
    # Il loop gestisce la variabile di classe round e si chiuderá quando
    # il dealer raggiunge uno score di 17 o piú.
    # 1. Dealer da le prime due mani di carte
    # 2. Calcolare i punteggi
    # 3. Scelte dei giocatori su cosa fare
    # 4. Dealer da la mano successiva
    # 3 e 4 si ripetono fino a conclusione del while
    def start_game(self):
        
        # First two hands of cards
        self.dealer.deale_first_two_hands_cards(self.num_players, self.names_players)

        # Update round class variable
        round = 2
        
        # Check start score of Dealer
        score_dealer = self.compute_score(self.dealer.get_cards())
        # Add dealer score to Dictionary Score in Game class
        self.score['Dealer'] = score_dealer

        # Check start score of players
        for player in range(self.num_players):
            score_player = self.compute_score(self.names_players[player].get_cards())
            # Add player score to Dictionary Score in Game class
            self.score[self.names_players[player].get_name()] = score_player

        # Start gaming loop until the dealer score is either 17 or more
        
        
            




start = Game() 
start.start_game()

print(start.get_score())