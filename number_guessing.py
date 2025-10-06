import random

def drawnumber():
    x = random.randint(0, 100)
    return x

def beninging():
    print("Welcome to the number guessing game! The computer will choose a SEMI-random number that you have to guess. The computer will always tell you if you guessed too big or too small if you don't succeed at each try!")

def guessnumber():
    guess = int(input("Guess the number!\n"))
    return guess

def difficulty():
    l = input("Choose your difficulty! Type 'easy' if you want an easy game and 'hard' if you want a hard game\n")
    if l == "easy":
        diff = 10
    elif l == "difficult":
        diff = 5
    else:
        print("Please pay attention to the messages on screen. As you didn't, I'll have to choose a difficulty myself!")
        diff = 3
    return diff

def checknumber(x, y):
    if x > y:
        print("Too small")
        tuk = False
    elif x < y:
        print("Too big")
        tuk =  False
    else:
        ("Right on point!")
        tuk =  True
    return tuk

def ending(success, x):
    if success:
        print("Congratulations! You won!")
    else:
        print(f"You lost. The number was {x}")


def main():
    beninging()
    success = False
    tries = difficulty()
    true_number = drawnumber()
    while tries > 0:
        guessed_number = guessnumber()
        if checknumber(true_number, guessed_number):
            success = True
            break
        tries = tries - 1
    ending(success, true_number)

main()
