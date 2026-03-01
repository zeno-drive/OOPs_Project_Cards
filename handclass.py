import random
"""
API REFERENCE: Card Management System
====================================

CLASS: Card
-----------
• Attributes:
    - number (str)  : The rank of the card (e.g., "ace", "10", "king").
    - symbol (str)  : The suit (♣️, ♠️, ♥️, ♦️).
    - visible (bool) : Visibility state; if False, returns "Card facedown".
• Methods:
    - flip_card()    -> None : Toggles the visibility state (True/False).
    - get_color()    -> str  : Returns 'black' for ♣️/♠️ or 'red' for ♥️/♦️.
    - get_type()     -> str  : Returns 'number_card', 'face_card', or 'ace_card'.

CLASS: Deck
-----------
• Attributes:
    - deck (list[Card]) : The stack of Card objects currently in the deck.
• Methods:
    - shuffle(times) -> None : Randomizes the deck order (default 1 time).
    - draw_card(vis) -> Card : Pops and returns the top card with specified visibility.
    - add_card(card) -> None : Appends a Card object back to the deck.
    - get_residue_cards() -> list[Card] : Returns the current list of cards.

CLASS: Hand
-----------
• Attributes:
    - cash (int)     : Current monetary balance for betting.
    - capacity (int) : Max number of cards the hand can hold.
    - hand (list)    : List of Card objects currently held.
• Methods:
    - place_bet(amt) -> int  : Deducts amount from cash and returns it as an integer.
    - add_card(deck, vis) -> None : Draws a card from a Deck and appends it to hand.
"""
NUMBERS = ["ace"]+[str(i) for i in range(2, 11)]+["jack", "queen", "king"]
SYMBOLS = ["♣️ ", "♠️ ", "♥️ ", "♦️ "]


class Card:
    """
    Represents a single playing card with a value, suit, and visibility state.

    Attributes:
        number (str): The value of the card (e.g., 'ace', '2', 'king').
        symbol (str): The suit symbol (e.g., '♣️ ', '♥️ ').
        visible (bool): Whether the card's value is currently face-up.
    """

    def __init__(self, number, symbol, visible=True):
        """
        Initializes a Card instance with a specific value and suit.

        Args:
            number (str): The rank of the card.
            symbol (str): The suit symbol of the card.
            visible (bool, optional): Initial visibility state. Defaults to True.
        """
        self.number = number
        self.symbol = symbol
        self.visible = visible

    def __str__(self):
        """Returns a string representation of the card, showing 'facedown' if hidden."""
        if self.visible == True:
            return f"('{self.number}','{self.symbol} ')"
        else:
            return "HIDDEN"

    def __repr__(self):
        """Returns a technical representation of the card."""
        if self.visible == True:
            return f"({self.number},{self.symbol} )"
        else:
            return "HIDDEN"

    def flip_card(self):
        """Toggles the card visibility between face-up (True) and face-down (False)."""
        self.visible = not self.visible

    def get_color(self):
        """
        Determines the color of the card based on its suit.

        Returns:
            str: 'black' for clubs/spades, 'red' for hearts/diamonds.

        Raises:
            ValueError: If the symbol is not a recognized suit in SYMBOLS.
        """

        if (self.symbol == "♣️ ") or (self.symbol == "♠️ "):
            return "black"
        elif (self.symbol == "♥️ ") or (self.symbol == "♦️ "):
            return "red"
        else:
            raise ValueError("invalid card")

    def get_type(self):
        """
        Categorizes the card into its gameplay type for Blackjack.

        Returns:
            str: 'number_card', 'face_card', or 'ace_card'.

        Raises:
            ValueError: If the number is not a recognized rank in NUMBERS.
        """
        if self.number in NUMBERS[1:10]:
            return "number_card"
        elif self.number in ["jack", "queen", "king"]:
            return "face_card"
        elif self.number == "ace":
            return "ace_card"
        else:
            raise ValueError("invalid card")

    @property
    def visible(self):
        """bool: Gets or sets the visibility of the card."""
        return self._visible

    @visible.setter
    def visible(self, value):
        if type(value) != bool:
            raise ValueError("Invalid visibility")
        self._visible = value

    @property
    def number(self):
        """str: Gets or sets the rank of the card."""
        return self._number

    @number.setter
    def number(self, value):
        if value not in NUMBERS:
            raise ValueError("Invalid number")
        self._number = value

    @property
    def symbol(self):
        """str: Gets or sets the suit symbol of the card."""
        return self._symbol

    @symbol.setter
    def symbol(self, value):
        if value not in SYMBOLS:
            raise ValueError("Invalid symbol")
        self._symbol = value


class Deck:
    """
    Manages a collection of Card objects, providing methods to draw, shuffle, and add cards.

    Attributes:
        deck (list[Card]): The current stack of Card instances.
    """

    def __init__(self, deck=None):
        """
        Initializes the Deck. Generates a standard 52-card set if no list is provided.

        Args:
            deck (list[Card], optional): A custom list of Card objects. Defaults to None.
        """

        if deck is None:
            self.deck = [Card(n, s) for n in NUMBERS for s in SYMBOLS]
        else:
            self.deck = deck

    def shuffle(self, times=1):
        """
        Randomly rearranges the Card objects in the deck.

        Args:
            times (int, optional): Number of times to perform the shuffle. Defaults to 1.

        Raises:
            TypeError: If 'times' is not an integer.
            ValueError: If 'times' is less than 1.
        """
        if not isinstance(times, int):
            raise TypeError("Shuffle times must be an integer.")
        if times < 1:
            raise ValueError("Shuffle times must be at least 1.")

        for _ in range(times):
            random.shuffle(self.deck)

    def draw_card(self, visible=True):
        """
        Pops the top card from the deck.

        Args:
            visible (bool, optional): Visibility of the drawn card. Defaults to True.

        Returns:
            Card: The drawn Card object.

        Raises:
            IndexError: If the deck is empty.
        """
        if not self.deck:
            raise IndexError("Cannot draw from an empty deck.")
        drawn_card = self.deck.pop()
        drawn_card.visible = visible
        return drawn_card

    def get_residue_cards(self):
        """
        Returns the list of remaining cards in the deck.

        Returns:
            list[Card]: Current deck contents.
        """
        return self.deck

    def add_card(self, card):
        """
        Adds a Card instance to the deck.

        Args:
            card (Card): The Card object to be added.

        Raises:
            ValueError: If 'card' is not a Card instance.
        """
        if type(card) != Card:
            raise ValueError("Only cards can be added to deck")
        self.deck.append(card)

    def __str__(self):
        """Returns a string showing the number of cards remaining."""
        return f"The deck has {len(self.deck)} cards"


class Hand:
    """
    Represents a hand of cards held by a player or dealer, including a cash balance.

    Attributes:
        capacity (int): Maximum cards the hand can hold.
        cash (int): Current monetary balance for betting.
        hand (list[Card]): List of Card objects currently held.
    """

    def __init__(self, cash=100, capacity=10):
        """
        Initializes a Hand with a starting cash balance and card capacity.

        Args:
            cash (int, optional): Starting balance. Defaults to 100.
            capacity (int, optional): Max cards allowed. Defaults to 10.
        """
        self.capacity = capacity
        self.cash = cash
        self.hand = []

    def __str__(self):
        """Returns a readable list of cards in the hand and its capacity."""
        if self.hand == []:
            return f"The hand has no cards yet (capacity : {self.capacity})"
        return f"The hand has {self.hand} (capacity : {self.capacity})"

    def place_bet(self, amount):
        """
        Subtracts a bet amount from the cash balance.

        Args:
            amount (int): The amount of money to bet.

        Returns:
            int: The bet amount if successful, or 0 if balance is insufficient.
        """
        try:
            self.cash -= amount
            return amount
        except ValueError:
            print("You don't have enough money for that bet!")
            return 0

    def add_card(self, deck: Deck, visible=True):
        """
        Draws a card from a Deck and adds it to the hand.

        Args:
            deck (Deck): The Deck instance to draw from.
            visible (bool, optional): Visibility of the drawn card. Defaults to True.

        Raises:
            ValueError: If the hand is full or 'deck' is not a Deck instance.
        """

        if len(self.hand)+1 > self.capacity:
            raise ValueError("hand reached capacity")
        if type(deck) != Deck:
            raise ValueError("card must be drawn from a deck")
        new_card = deck.draw_card(visible)
        self.hand.append(new_card)

    @property
    def capacity(self):
        """int: Gets or sets the hand capacity."""
        return self._capacity

    @capacity.setter
    def capacity(self, value):
        if type(value) != int:
            raise ValueError
        self._capacity = value

    @property
    def cash(self):
        """int: Gets or sets the current cash balance."""
        return self._cash

    @cash.setter
    def cash(self, value):
        if type(value) != int:
            raise ValueError
        if value < 0:
            raise ValueError("insufficient balance")
        self._cash = value


def main():
    pass


if __name__ == "__main__":
    main()
