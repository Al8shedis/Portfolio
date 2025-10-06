#blind bidding. Have x people type name and price, hide everything after each one, check who put in the highest price and print out the name.
import os

dit = {}
t = True
def clear():
    os.system('clear')

def bidding():
    name = input("What is your name?\n")
    bid = int(input('How much do you want to bid?\n'))
    dit.update({name: bid})

def main(t):
    print("Weclome to the blind bidding game!")
    bidding()
    while t == True:
        clear()
        x = input("Are there other bidders in the room? Please type 'yes' or 'no'\n")
        if x.lower() == "yes":
            bidding()
        else:
            winner = max(dit, key=dit.get)
            amount = dit.get(winner)
            print(f"The winner of the bid is {winner} who bid {amount}!")
            t = False

main(t)
