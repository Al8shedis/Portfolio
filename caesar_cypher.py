'''
Caesar Cypher = encode a message by moving each letter x spaces forward in the alphabet.
+ 1. lista alfabetu
2. funkcja przesuwająca litery: dla każdej litery kolejno, sprawdzać która litera w liście alfabetu jest identyczna, jaki ma index, dodać x do indeksu, znaleźć nową literę, zastąpić starą nową
+ 3. Najlepiej zamienić string który użytkownik wprowadza w listę, a potem po zmianie liter listę w string znowu. Dwie funkcje na to.
4. funkcja dekodująca: to samo ale w drugą stronę.
5. zapytanie użytkownika czy chce zakodować czy dekodować
6. Przełożenie wyniku poprzedniej operacji (kodowanie) do następne operacji (dekodowanie)
'''

alp = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
tuk = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '0', '1', '2', '3', '4', '5'] #lista dla porównania indeksów do analizowania błędów


def filltemp():
    '''
    change string to list
    '''
    global temp
    temp = []
    for i in range(len(word)):
        temp.append(word[i])
    return temp

def makestring(lista):
    '''
    change list to string
    '''
    global fin
    fin = ""
    for i in lista:
        fin += i
    return fin


def swicharoo():
    '''
    for each element (one letter string) in temp find an identical element in alp list.
    find letter with index bigger by x
    add new letter to new list
    '''
    global new
    new = []
    for j in temp:
        for k in alp:
            if j == k:
                try:
                    s = alp.index(k) + nr
                    new.append(alp[s])
                except IndexError:
                    '''
                    1. take total index and substract element index = ile brakuje do końca alfabetu
                    2. od nr odjąć co brakuje
                    3. iść nowym numerem od początku alfabetu
                    '''
                    t = len(alp) - alp.index(k)
                    c = nr - t
                    new.append(alp[c])
    return new

def switchback():
    '''
    for each element (one letter string) in list made of coded word find an identical letter in alp list.
    find letter with index smaller by x
    add new letter to new list
    '''
    global back
    back = []
    if z1 == 0:
        temp = new
    for j in temp:
        for k in alp:
            if j == k:
                if nr <= alp.index(k):
                    s = alp.index(k) - nr
                    back.append(alp[s])
                else:
                    '''
                    1. Obliczyć po cofnięciu do początku alfabetu ile zostało do cofnięcia
                    2. od całkowitej długości listy odjąć ile brakuje (idziemy od końca listy w tył)
                    '''
                    f = nr - alp.index(k)
                    t = len(alp) - f
                    back.append(alp[t])
    return back

def encode():
    global word
    global nr
    word = input("What word do you want to encode?\n")
    nr = int(input("What shift do you need? Please specify with a number.\n"))
    filltemp()
    swicharoo()
    makestring(new)
    print(f"Your encoded word is: {fin}")
    return word, nr, new

def decode():
    q = input("Do you want to decode a new word or the previous word?\nPlease choose n for and p for previous\n")
    global z1
    if q == "n":
        global word
        global nr
        word = input("What word do you want to encode?\n")
        nr = int(input("What shift was this message encoded with? Please specify with a number.\n"))
        z1 = 1
        filltemp()
    else:
        z1 = 0
    switchback()
    makestring(back)
    print(f'Your decoded message:\n{fin}')

def action():
    print("Welcome to the Caesar Cypher Coder!")
    choice = input('Do you want to encode or decode a message?\nPLease choose e for encoding and d for decoding.\n')
    if choice == "e":
        encode()
    elif choice == "d":
        decode()
    else:
        print(f"Sadly, {choice} is not a valid choice. Try again.")
        action()
    c2 = input("Do you want to continue? Type 'yes' if so.\n")
    if c2 == "yes":
        action()
    else:
        print('Thank you for choosing Caesar Cypher Coder. Hope to see you again soon!')
        exit()

action()

