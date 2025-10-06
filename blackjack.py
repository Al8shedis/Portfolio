#Yeah, it is blackjack time. Yes. That blackjack. The card game. The long awaited. Yes.
#List of cards. Can't give the same card twice. Take cards out of the list? Make two lists, one to fix the other after a game? Use 10 or K, J and Q for figureheads?
#Choose 2 random cards for me, 2 for computer. Print out one computer card.
#give option to take another card or pass
import random

cards = [2, 3, 4, 5, 6, 7, 8, 9, 10, "J", "Q", "K", "A", 2, 3, 4, 5, 6, 7, 8, 9, 10, "J", "Q", "K", "A", 2, 3, 4, 5, 6, 7, 8, 9, 10, "J", "Q", "K", "A", 2, 3, 4, 5, 6, 7, 8, 9, "J", "Q", "K", "A"]

def sorting(lista):
    """
    Porządkuje elementy tak, aby liczby były pierwsze a stringi na końcu, przy czym jeśli w ręce istnieje as, to powinien być ostatnią kartą.
    """
    let = []
    new = []
    a = []
    for i in lista:
        if type(i) == int:
            new.append(i)
        else:
            if i == "A":
                a.append(i)
            else:
                let.append(i)
    let.extend(a)
    new.extend(let)
    lista = new
    return lista

def pick(deck):
    """
    Wybiera losowy element z talii kart, dodaje go do wywołanej listy, a następnie usuwa z talii
    """
    x = random.choice(deck)
    deck.remove(x)
    return x

def counting(lista):
    """
    Liczy ile aktualnie wynosi suma kart
    """
    total = 0
    hand = sorting(lista)
    for i in hand:
        if type(i) == int:
            total += i
        else:
            if i == "A":
                if total > 10:
                    l = 1
                else:
                    l = 11
            else:
                l = 10
            total += l
    return total

def compare(mine, his):
    """
    Sprawdza kto wygrał
    """
    win = ""
    if mine == 21:
        win = "eye"
    elif his > 21:
        if mine > 21:
            win = "lost"
        else:
            win = "won"
    elif mine > 21:
        win = "lost"
    elif mine == his:
        win = "remis"
    else:
        if his > mine:
            win = "lost"
        else:
            win = "won"
    return win


def main():
    deck = []
    deck.extend(cards)
    win = ""
    mine = 0
    his = 0
    hand = []
    comp = []
    hand.append(pick(deck))
    comp.append(pick(deck))
    print(f"First of computer's cards: {comp}")
    hand.append(pick(deck))
    comp.append(pick(deck))
    drawing = True
    yeses = ["yes", "y", "yeah", "sure"]
    while drawing == True:
        his = counting(comp)
        if his < 18:
            comp.append(pick(deck))
        print(f"Your cards: {hand}")
        mine = counting(hand)
        print(f"Your total is {mine}.")
        ch1 = input("Do you want to get a new card?\n")
        if ch1.lower() in yeses:
            card = pick(deck)
            hand.append(card)
            print(f"Your new card is {card}.")
            mine = counting(hand)
            if mine > 20:
                drawing = False
                break
            else:
                continue
        else:
            break
    his = counting(comp)
    if drawing == True:
        while his < 18:
            comp.append(pick(deck))
            his = counting(comp)
    print(f"Your cards: {hand}\nComputer's cards: {comp}")
    print(f"Your total is {mine}, the computer's total is {his}.")
    win = compare(mine, his)
    if win == "won":
        print("Congratulations, you've won!")
    elif win == "eye":
        print("You hit Blackjack! You've won!")
    elif win == "remis":
        print("It's a draw!")
    elif win == "lost":
        print("How sad, you've lost")
    else:
        print("Actually I have no idea what happened.")
    ch2 = input("How about another round?\nyes = y, no = n\n")
    if ch2 in yeses:
        main()

main()
