# SORRY FOR MY ENGLISH!!! I'M LITLE STUPID SO A I HAVE SOME ISSUES. BE GENTLE PLEASE
#######################################################################################
##This script is a simple simulation of BlackJack CLI without money, just for fun! :)##
##It will use just 1 deck.(for simplicity)                                           ##
##Rules used...                                                                      ##
##  1 Max value is 21.                                                               ##   
##  2 BlackJack = 21 with just 2 cards                                               ##
##  3 Players and Dealer lose if exceede 21                                          ##   
##  4 I thik is enough for my knowlegdes                                             ##
#######################################################################################
import random


# This is the Dealer class
# He controls the deck and deale cards to all players on the table
class Dealer:

    def __init__(self, deck):
        self.deck = deck  # object deck 
        self.cards = [] # cards owned from dealer 
        #self.score = 0

    def get_score(self):
        return self.score

    def get_cards(self):
        return self.cards

    def add_card(self, new_card):
        self.cards.append(new_card)

    def update_score(self, new_score):
        self.score += new_score

    def show_cards(self):
        print()
        print("Dealer's cards on the table:")
        for card in self.cards:
            print("{} {}".format(card[0], card[1]))

    # This method deale one card to dealer first and after to all players 
    # and modify list of owned cards by all tplayers and dealer
    def deale_first_two_hands_cards(self, number_of_players, list_player_objs):
        # This for is for 2 hands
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
            
    def deale_one_card(self, player):
        if (self.deck.len_deck() - 1) > 0:
            card = self.deck.get_card()
            # Add card to any player obj
            player.add_card(card)

# This is a player Player class
# He just play and makes choices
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

    def dust(self):
        self.cards = [("No", "cards")]

    def get_score(self):
        return self.score

    def update_score(self, new_score):
        self.score += new_score

    def make_choice(self, choice):
        pass

    def show_cards(self):
        print()
        print("{you} your cards on the table:".format(you = self.get_name()))
        for card in self.cards:
            print("{} {}".format(card[0], card[1]))    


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


# This class rapresents the TABLE and the GAME.
# It store score of all players on the table

class Game:
   
    def __init__(self):
        # Print Greetings at start of script
        print("Welcome to BlackJack Table!")
        print()

        # Tracks hands of cards
        self.round = 0
        # Tracks scores about all table
        self.score = {}
        # Tracks who wins by a BlackJack after first two hands of cards 
        self.blackjack_wins = []
        # Tracks final winner(s)
        self.winners = []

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
        print()
        return names

    # Check if someone have BlackJack.
    # Return True or False
    def check_BlackJack_on_table(self, score):
        blackjack = False
        for name in self.score:
            if self.score[name] == 21:
                self.blackjack_wins.append((name, self.score[name]))
                blackjack = True
        return blackjack

    # Valuate points of all player's cards
    # 11, 12, 13 is equal to 10 points
    # 1 is equal to 11 points or 1 point, it depends on the player
    def compute_score(self, cards):
        score = 0
        # This list is going to contain as many True values as 1 in the cards 
        one_is_in = []
        for card in cards:
            if card[0] == 11 or card[0] == 12 or card[0] == 13:
                score += 10
            elif card[0] == 1:
                score += 11
                one_is_in.append(True)
            else:
                score += card[0]
        # Here we valuate the value of 1 card.
        # if player dust it reduce by 10 until score <= 21
        while score > 21 and True in one_is_in:
            score -= 10
        return score

    # Show the score's situation on the table 
    def show_table(self):
        print()
        print("This is the situation on the table.")
        print()

        # If round variable is <= 2 we are in the first two hands so the second dealer's card is face down otherwise all dealer's cards are face up  
        if self.round <= 2:
            # Show Dealer's first card only, the sencond is face down.
            print("Dealer have on the Table one card face down: ", end = " ")
            print("{} {}".format(self.dealer.get_cards()[0][0], self.dealer.get_cards()[0][1]), end = " ")
            print()
        else:
            # Dealer face up all his cards
            print("Dealer have on the Table : ", end = " ")
            for card in self.dealer.get_cards():
                print("{} {}".format(card[0], card[1]), end = " ")
            print()

        # Show all players's cards
        for player in self.names_players:
            print("{} have on the Table: ".format(player.get_name()), end = " ")
            for card in player.get_cards():
                print("{} {}".format(card[0], card[1]), end = " ")
            print()
        print()
        


    # This method provides first two hands by the Dealer and compute the score on the table 
    def start_first_two_hands(self):
        print("**************************************")
        print("*Dealer deale two hands of the cards.*")
        print("**************************************")

        # First two hands of cards
        self.dealer.deale_first_two_hands_cards(self.num_players, self.names_players)

        # Update round class variable
        self.round = 2
        
        # Check start score of Dealer
        score_dealer = self.compute_score(self.dealer.get_cards())
        # Add dealer score to Dictionary Score in Game class
        self.score['Dealer'] = score_dealer

        # Check start score of players
        for player in range(self.num_players):
            score_player = self.compute_score(self.names_players[player].get_cards())
            # Add player score to Dictionary Score in Game class
            self.score[self.names_players[player].get_name()] = score_player
    
    # This method checks final winner(s) 
    def valuate_winner(self):
        values = list(self.score.values())
        for name in self.score:
            if self.score[name] == max(values):
                self.winners.append((name, self.score[name]))
        
    # This method print final situation and who is the winner
    def show_winners(self):
        print("Game is over!...THE WINNER(S) IS(ARE)...:")
        if len(self.winners) > 1:
            print("We have a draw score")
            for win in self.winners:
                print("{win} have {points} points!".format(win = win[0], points = win[1]))
        else:
            print("{win} with {points} points!".format(win = self.winners[0][0], points = self.winners[0][1]))

    
    def

    
    
    # il dealer raggiunge uno score di 17 o piú.
    # 1. Dealer da le prime due mani di carte
    # 2. Calcolare i punteggi
    # 3. Scelte dei giocatori su cosa fare
    # 4. Dealer da la mano successiva
    # 3 e 4 si ripetono fino a conclusione del while

    # This method start hole actions in the game
    def start_game(self):
        # Start game. Dealer deale two hands of cards for hole the table
        self.start_first_two_hands()
        # Test score values
        #print("Dopo distribuzione carte"); print(self.score['Dealer'])
       
        # Check if there are a winner with blackjack
        if self.check_BlackJack_on_table(self.get_score()):
            #print(self.blackjack_wins)
            print("\n_______WE HAVE BLACKJACK!!!!______")
            for win in self.blackjack_wins:
                print('"{win}" HAVE A BlackJack!'.format(win = win[0]))
            return self.blackjack_wins
        else:
            print("NO ONE HAVE BlackJack!!!....SO GO ON!\n")

        # Show situation on the table
        self.show_table()
        
        # Start real game 
        # Any players needs make him choices
        for player in self.names_players:
            # The player continues choice until stand.
            game_go_on = True
            while game_go_on:
                print("\n{} what do you want to do?\n".format(player.get_name()))
                print("You Have: ")
                print("1.Hit")
                print("2.Stand")
                #print("3.Look cards")
                #print("4.Look table")
                print("3.Surrender")
                choice = input("Make your choice ----> ")
                # Valuate any input from user
                if choice == "1":
                    #print("\n_____You receive a card_____\n")
                    self.dealer.deale_one_card(player)
                    #player.show_cards()

                    # Add score
                    self.score[player.get_name()] = self.compute_score(player.get_cards())

                    # check if current player BUST. 
                    # In case yes need remove from score Dictionary
                    if self.score[player.get_name()] > 21:
                        self.score.pop(player.get_name())
                        print("!!!!!{} dusts!...You are out!!!!!".format(player.get_name()))
                        player.dust()
                        game_go_on = False

                elif choice == "2":
                    break
                #elif choice == "3":
                    #player.show_cards()
                #elif choice == "4":
                    #self.show_table()
                elif choice == "3":
                    self.score.pop(player.get_name())
                    print("{}, you are out".format(player.get_name()))
                    player.dust()
                    break
                else:
                    print("{} insert a correct choice please.".format(player.get_name()))

                # Show situation on the table after any choice
                self.show_table()
                # tests players
                #print(self.score)

        self.round += 1
        # Test score
        #print("Controllo punteggio dopo scelta players")
        #print(self.score)

        # Now Dealer take up a card from deck until score >= 17
        # Check if there are players on the table still
        if len(self.score) > 1:
            while self.score['Dealer'] < 17:
                # Dealer take up a card from deck
                self.dealer.deale_one_card(self.dealer)
                # Game update score    
                self.score['Dealer'] = self.compute_score(self.dealer.get_cards())

            # check if Dealer BUST. 
            # In case yes need remove from score Dictionary
            if self.score['Dealer'] > 21:
                self.score.pop('Dealer')
                print("\nDealer lose!")
        else:
            # In the score dictionary there is just Dealer
            print("\nDealer wins!!!")
            exit()

        # Tests on winners's list and BlackJack_wins's list
        #print()
        #print(self.score)

        # Show situation on the table 
        self.show_table()

        # Create list of the final winner(s)
        self.valuate_winner()
        self.show_winners()

           

        
        
            




start = Game() 
start.start_game() # this return  a list of tuples

