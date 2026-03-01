import pytest
from handclass import Card, Hand, Deck

# --- CARD TESTS ---


def test_deck_length():
    d = Deck()
    assert len(d.deck) == 52

def test_card_info():
    c = Card("ace", "♠️ ")
    assert str(c) == "('ace','♠️ ')"
def test_card_creation():
    """Test if a card initializes with correct values."""
    c = Card("ace", "♠️ ")
    assert c.number == "ace"
    assert c.symbol == "♠️ "
    assert c.visible is True

def test_card_invalid_number():
    """Test if setter blocks an invalid card rank."""
    with pytest.raises(ValueError, match="Invalid number"):
        Card("11", "♠️ ")  # 11 is not in NUMBERS

def test_card_get_color():
    """Test the color logic."""
    red_card = Card("5", "♥️ ")
    black_card = Card("10", "♣️ ")
    assert red_card.get_color() == "red"
    assert black_card.get_color() == "black"

def test_card_flip():
    """Test the toggle visibility method."""
    c = Card("king", "♦️ ")
    c.flip_card()
    assert c.visible is False
    assert str(c) == "Card facedown"

# --- DECK TESTS ---

def test_deck_initialization():
    """Ensure a fresh deck has 52 cards."""
    d = Deck()
    assert len(d.deck) == 52

def test_deck_draw():
    """Ensure drawing a card reduces deck size and returns a Card object."""
    d = Deck()
    drawn = d.draw_card()
    assert isinstance(drawn, Card)
    assert len(d.deck) == 51

# --- HAND TESTS ---

def test_hand_add_card():
    """Test drawing from deck into a hand."""
    d = Deck()
    h = Hand(capacity=2)
    h.add_card(d)
    assert len(h.hand) == 1
    assert len(d.deck) == 51

def test_hand_capacity_overflow():
    """Ensure hand blocks drawing past its limit."""
    d = Deck()
    h = Hand(capacity=1)
    h.add_card(d)
    with pytest.raises(ValueError, match="hand reached capacity"):
        h.add_card(d)

def test_hand_invalid_deck():
    """Ensure hand only accepts a real Deck object."""
    h = Hand()
    with pytest.raises(ValueError, match="card must be drawn from a deck"):
        h.add_card("Not a deck")
