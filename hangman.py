'''
1. Pick random words and check
2. Hide middle of the word
3. Function for user's letter input and checking if letter exists in word, how many times
4. Filling in the letters
5. Adding function for when user guesses wrong letter with a timer and gamover when timer reaches x
6. If letters correctly fill the word: win
'''

import random

words = ["cough", "hyacinth", "nut", "bottle", "unforgettable", "lullaby", "forgotten", "peony", "look", "stone", "alphabet", "table", "dinner"]

chosen = random.choice(words)
l = len(chosen)
ph = [] #ph == place holder
missing = chosen
tries = 11

#tworzenie słowa w formacie x _ _ _ _ _ z

for i in range(l):
        ph.append("_ ")

def create_phs(): #phs == place holder string
    global phs
    phs = ""
    for e in ph:
        phs += e
    return phs


"""
1. Wprowadzenie treści od użytkownika (guess)
2. Sprawdzanie czy guess to słowo czy litera
3. Jeśli słowo: sprawdzanie czy jest to właściwe słowo
4. Jeśli litera: sprawdzanie czy litera należy do słowa.
5. Jeśli należy: liczenie ile razy
"""
while tries != 0:
    create_phs()
    if phs == chosen:
        print(f"Congratulations: You found the word! It was {phs}.")
        break
    elif tries == 1:
        print(f"Oh no! You've run out of chances! The word you were looking for was {chosen}.")
        break
    else:
        print(f"You have {tries-1} more chances.")
        print(phs)
        guess = input("Guess the word or letter\n")
        if len(guess)>1:
            if chosen.lower() == guess.lower():
                print("You win!")
                break
            else:
                tries = tries-1
                print(f"Wrong!")
        else:
            if guess in missing:
                n = 0
                for x in missing: # for x in z -> jeżeli z jest "abcdefgh" x staje się a. w następnej iteracji b itp.
                    if x == guess:
                        n += 1
                tries = tries-1
                if n == 1:
                    print(f"{guess} appears {n} time in the word!")
                else:
                    print(f"{guess} appears {n} times in the word!")

                for j in range(len(ph)):
                    if chosen[j] == guess:
                        ph[j] = guess # stringi są constantami co oznacza że nie są variablami
            else:
                tries = tries-1
                print(f"Sadly, {guess} is not part of the string.")








