#cards need 2 things:
#name, description
#deck needs a number of cards, so probably an initialize(reset) and a shuffle function
#there needs to be a "discard" method for cards, which clears a card's area (set to 0?)

#import random library (will be following Haseeb Zeeshan's card game tutorial for a good chunk of the python)
import random

class Card:
    def __init__(self, name, desc):
        self.name = name
        self.desc = desc
    def discard(self):
        self.name = None
        self.desc = None
    def print(self):
        print(self.name)
        print(self.desc)

def draw(deck, hand): #used for drawing a card
    drawncard = deck[0]
    deck.remove(deck[0])
    cardsHeld =0
    for idx,card in enumerate(hand):
        if (card.name == None):
            hand[idx] =drawncard
            break
        else:
            cardsHeld += 1
        if (cardsHeld >=len(hand)):
            hand.append(drawncard)
            print("hand expansion!")
            break

def deckInit(deck): #set up the deck's curses
    # thank you to w3schools for the tutorial making this!
    with open("names.txt") as names:
        for x in names:
            deck.append(Card(x, None))
    with open("desc.txt") as desc:
        for idx, x in enumerate(desc):
            deck[idx].desc = x
    #that added the curses, let's add the time bonuses and other powers!
    for x in range(25): #25 2min time bonuses
        deck.append(Card("Time Bonus: 2min", "Adds 2 minutes to your final time if held when caught."))
    for x in range(15): #15 4min time bonuses
        deck.append(Card("Time Bonus: 4min", "Adds 4 minutes to your final time if held when caught."))
    for x in range(10): #10 6min time bonuses
        deck.append(Card("Time Bonus: 6min", "Adds 6 minutes to your final time if held when caught."))
    for x in range(3): #3 8min time bonuses
        deck.append(Card("Time Bonus: 8min", "Adds 8 minutes to your final time if held when caught."))
    for x in range(2): #2 12min time bonuses
        deck.append(Card("Time Bonus: 12min", "Adds 12 minutes to your final time if held when caught."))
    for x in range(4): #randomize
        deck.append(Card("Randomize","The next question asked by the seeker is changed to another random question in the same category. Discard upon use."))
    for x in range(4): #veto
        deck.append(Card("Veto", "Veto the next question asked by the seekers. Discard upon use."))
    for x in range(2): #duplicate
        deck.append(Card("Duplicate", "Duplicate any card held in hand. Discard upon use."))
    deck.append(Card("Move","Reveal this card, and for 15 minutes afterwards, you may choose to move your hiding zone. Discard upon use."))
    for x in range(4):#d1d2
        deck.append(Card("Discard 1, Draw 2","Discard 1 card, draw 2 cards."))
    for x in range(4):#d2d3
        deck.append(Card("Discard 2, Draw 3", "Discard 2 cards, draw 3 cards."))
    for x in range(2):#dr1exp1
        deck.append(Card("Draw 1, Expand 1", "Draw 1 card, expand hand size permanently by 1"))

def shuffle(ordered_deck):
    shuffled_deck = []
    # Shuffler for ordered_deck
    for shuffle in ordered_deck:
        shuffled_deck.insert(random.randint(0, 100), shuffle)
    a = 0  # deckcheck, make sure it's shuffled and nothing duped
    for x in shuffled_deck:
        if (x.name == "Time Bonus: 2min"):
            a = a + 1
    if (a != 25):
        print("i don't believe this is shuffled correctly, try resetting")
    return (shuffled_deck)

#startup code, everything else should be callable as methods
ordered_deck = []
deckInit(ordered_deck)
shuffled_deck = shuffle(ordered_deck)


#hand!

hand = [Card(None,None),Card(None,None),Card(None,None),Card(None,None),Card(None,None),Card(None,None)]

def expand(hand):
    hand.append(Card(None,None))

draw(shuffled_deck, hand)
draw(shuffled_deck, hand)
draw(shuffled_deck, hand)

for x in range(3):
    hand[x].print()

hand[1].discard()

for x in range(3):
    hand[x].print()