from handclass import Hand, Card, Deck
BLACKJACK_LIMIT = 21


def main():
    # ---------------------initialize---------------------
    deck = Deck()
    deck.shuffle(10)
    dealer = Hand()
    player = Hand()
    dealer_point = 0
    point = 0

    # ----------------------------------------------------
    # -------------------first turn-----------------------

    bet_amount=int(input("How much do u want to bet? "))
    bet=player.place_bet(bet_amount)
    pot=bet*2
    dealer.add_card(deck, visible=False)
    dealer.add_card(deck)
    print(f"dealer shows hand {dealer.hand}")

    player.add_card(deck)
    point = calculate_points(player)
    print(f"players hand {player.hand} | player points {point}")

    # --------------------second turn-----------------------
    dealer_point = calculate_points(dealer)

    while 0 <= point <= 21:
        cursor = input("Do you want to draw a card? (y/n)").lower().strip()
        if cursor == "y":
            player.add_card(deck)
            point = calculate_points(player)
            print(f"players hand {player.hand} | player points {point}")
            if point == -1:
                break
        elif cursor == "n":
            break
        else:
            print("Invalid Input type (y or n)")
    if point == -1:
        dealer.hand[0].flip_card()
        print(f"dealer reveals hand {dealer.hand}")
        print(f"players hand {player.hand} | player busted")

    # --------------------dealer hit loop------------------------
    dealer.hand[0].flip_card()
    print(f"dealer reveals hand {dealer.hand}")
    if point != -1:
        while 0 <= dealer_point < 17:
            dealer.add_card(deck)

            print(dealer.hand)
            dealer_point = calculate_points(dealer)
            print("Dealer draws a card..")
    # -----------------------------------------------------------

   # ------------------ Outcome & Payout ----------------
    print("\n" + "="*30)
    if point == -1:
        print("RESULT: Player Busted! House wins.")
        dealer.cash += pot
    elif dealer_point == -1:
        print("RESULT: Dealer Busted! Player wins!")
        player.cash += pot
    elif point > dealer_point:
        print(f"RESULT: Player wins {point} to {dealer_point}!")
        player.cash += pot
    elif dealer_point > point:
        print(f"RESULT: House wins {dealer_point} to {point}!")
        dealer.cash += pot
    else:
        print("RESULT: It's a Tie (Push)!")
        player.cash += bet_amount
        dealer.cash += bet_amount

    print(f"FINAL BALANCES -> Player: ${player.cash} | Dealer: ${dealer.cash}")
    print("="*30)


def calculate_points(hand: Hand):
    point = 0
    ace_count = 0
    if not isinstance(hand, Hand):
        raise ValueError("input has to be Hand Type")
    for card in hand.hand:
        if card.get_type() == "number_card":
            point += int(card.number)
        elif card.get_type() == "ace_card":
            ace_count += 1
            point += 11
        else:  # face card
            point += 10
    while point > BLACKJACK_LIMIT and ace_count != 0:
        point -= 10
        ace_count -= 1

    return point if point <= BLACKJACK_LIMIT else -1


if __name__ == "__main__":
    main()
