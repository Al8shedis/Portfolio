'''
0. Funkcja zasady gry: wyrzuca na ekran opis jak grać

1. Funkcja początkowego rozdania: rozdaje graczom odpowiednią ilość płytek na początek.
Wciąga: deck, hand1, hand2, hand3, hand4
Zwraca: deck, hand1, hand2, hand3, hand4

2. Funkcja porządkowania: gra musi samodzielnie porządkować płytki gracza według typów, wartościami po kolei
Wciąga: handx
Zwraca: handx

3. Funkcja dobierania: musi dawać graczowi jeden losowy element z zestawu płytek i jednocześnie usuwać go z zestawu płytek (gracz + 1, deck - 1)
Wciąga: deck, handx, ostatnia wyrzucona
Zwraca: deck, handx, ostatnia wyrzucona

4. Funkcja wyrzucania: musi usuwać z ręki gracza wybraną płytkę i jednocześnie zmienać "ostatna wyrzucona" na tą płytkę, a opprzednią "ostatnia wyrzucona" wrzuca do "wyrzucone". Czyści konsolę dla następnego gracza.
Wciąga: handx, ostatnia wyrzucona
Zwraca: handx, ostatnia wyrzucona

5. Funkcja kwiatków: gra musi natychmiast o dobraniu kwiatka rozpoznawać go i dodawać go do zestawu kwiatków gracza, i jednosześnie dobrać dla gracza nową płytkę z zestawu płytek
Wciąga: handx, flowerx
Zwraca: handx, flowerx

6. FUNKCJA NIEMOŻLIWA: SENSOWNE ROZWIĄZANIE NIE ISTNIEJE PRZY GRZE NA JEDNYM URZĄDZENIU. WYMAGA STWORZENIA STRONY INTERNETOWEJ I DOSTĘPU KILKU URZĄDZEŃ NA RAZ.
Funkcja zawołań: gracz musi mieć możliwość zawołania "pong", "chi", "gong" lub "he", jeśli spełnia warunki do tego. Wtedy dobiera "ostatnia wyrzucona" zamiast dobrać z zestawu płytek. Musi natychmiast wystawić powstałą trójkę lub czwórkę. Musi automatycznie wygrywać jeśli zawołał "he". Musi określić warunki dla zawołań.
Wciąga: handx, tablex, ostatnia wyrzucona, aktualny gracz
Zwraca: handx, tablex, ostatnia wyrzucona, aktualny gracz
ROZWIĄZANIE TYMCZASOWE: Jeśli tylko jeden gracz spełnia warunki jednego z zawołań komputer ma zostać mu przekazany. Pokazują się jego płytki. Ma możliwość wyboru czy bierze płytkę czy nie. Jeśli więcej niż jeden gracz spełnia warunki jednego z zawołań dokonany jest wybór losowy i tylko ten gracz dostaje możliwość zawołania. Jeśli gracz spełnia warunki więcej niż jednego zawołania to mioże wybrać z którego chce skorzystać.
ROZWIĄZANIE TATY: mqtt (doczytać, synchronizacja po sieci)
ROZWIĄZANIE KOŃCOWE: wersja dla jednegfo gracza. Zawsze kiedy spełnia warunki do zawołania pojawia mu się możliwość wykonania zawołania. Jeśli równocześnie komputer ma taką możliwość, to komputer ma decyzję opóźnioną o określony czas (15 sekund?) Jeśli więcej niż jeden gracz komputera ma taką możliwość to decyzja który zawoła zostanie podjęta za pomocą losowania.

7. Funkcja doboru graczy: pozwala wybrać ile ludzi gra. Możliwe jest 1-4.
nie wpływa na zmienne.

8. Funkcja działania komputera: opisuje algorytm według którego komputer podejmuje decyzje podczas swojego ruchu. Na początek funkcja musi dawać graczowi czas na wykonanie zawołań dla "ostatnia wyrzucona".
Wciąga: handx, ostatnia wyrzucona
Zwraca: handx, ostatnia wyrzucona

9. Funkcja ponownej rozgrywki: po zwycięstwie pyta graczy czy chcą grać jeszcze raz. Resetuje zmienną deck, opróżnia ręce, kwiatki i stoły graczy, opróżnia zmienną "ostatnia wyrzucona" i wywołuje funkcję main.
Wciąga: deck, hand1-4, flower1-4, table1-4, ostatnia wyrzucona
Zwraca: deck, hand1-4, flower1-4, table1-4, ostatnia wyrzucona

10. Funkcja przekazania gracza: Do funkcji wchodzi zmienna "następny gracz". Zmienia go na następnego gracza.

11. Funkcja ruchu: wywołuje po kolei funkcje:
Funkcja doboru
Funkcja porządkowania
jeśli gracz jest komputerem: Funkcja działania komputera
jeśli gracz jest człowiekiem: Funkcja wyrzucania

12. Funkcja punktacji:
Sprawdza ilość punktów na podstawie składu ręki wygrywającej i kwiatków

13. Funkcja main: wywołuje funkcje po kolei:
Funkcja zasady gry
Funkcja doboru graczy
Funkcja początkowego rozdania
Funkcja ruchu
Funkcja zawołań
Funkcja przekazania gracza
Funkcja punktacji


Zmienne:
deck: słownik płytek na początku rozgrywki resetowany za pomocą słownika tiles.
hand1, hand2, hand3, hand4: słowniki płytek, osobny dla każdego gracza.
flower1, flower2, flower3, flower4: słowniki kwiatków, osobny dla każdego gracza
table1, table2, table3, table4: słowniki wystawionych zestawów gracza. Osobny dla każdego gracza
ostatnia wyrzucona: słownik zawierający ZAWSZE tylko jedną płytkę. Zmienia się z każdym ruchem. Powinien być zawsze wyświetlany.
big_table: słownik wszystkich wyrzuconych
następny gracz: integer
aktualny gracz: integer

Stałe:
tiles: zestaw wszystkich płytek



'''
import random
import logging
import random
from collections import Counter

logger = logging.getLogger(__name__)
LOG_LEVEL = logging.INFO # może być alternatywnie logging.DEBUG, logging.INFO, logging.WARNING, logging.ERROR, logging.CRITICAL
LOGGING_INFO = lambda x: logger.info(f'Entered {x}')
LOGGING_ERROR = lambda e, x: logger.error(f'Error {e} in function {x}')

"""
Tile dictionary:
tile name: (type, value)
names: xYz where x = set number, Y = type, z = value
types: 1 = bamboos (B), 2 = characters (C), 3 = dots (D), 4 = the four winds, 5 = the three dragons, 6 = the four seasons, 7 = the four gentelmen
types 1-3 are suits. Types 4-6 are honor tiles. Types 6-7 are flower tiles.
Consider adding images to every tile.
"""
tiles = {

    #Bamboos
    "1B1": (1, 1),
    "1B2": (1, 2),
    "1B3": (1, 3),
    "1B4": (1, 4),
    "1B5": (1, 5),
    "1B6": (1, 6),
    "1B7": (1, 7),
    "1B8": (1, 8),
    "1B9": (1, 9),

    "2B1": (1, 1),
    "2B2": (1, 2),
    "2B3": (1, 3),
    "2B4": (1, 4),
    "2B5": (1, 5),
    "2B6": (1, 6),
    "2B7": (1, 7),
    "2B8": (1, 8),
    "2B9": (1, 9),

    "3B1": (1, 1),
    "3B2": (1, 2),
    "3B3": (1, 3),
    "3B4": (1, 4),
    "3B5": (1, 5),
    "3B6": (1, 6),
    "3B7": (1, 7),
    "3B8": (1, 8),
    "3B9": (1, 9),

    "4B1": (1, 1),
    "4B2": (1, 2),
    "4B3": (1, 3),
    "4B4": (1, 4),
    "4B5": (1, 5),
    "4B6": (1, 6),
    "4B7": (1, 7),
    "4B8": (1, 8),
    "4B9": (1, 9),

    #Characters
    "1C1": (2, 1),
    "1C2": (2, 2),
    "1C3": (2, 3),
    "1C4": (2, 4),
    "1C5": (2, 5),
    "1C6": (2, 6),
    "1C7": (2, 7),
    "1C8": (2, 8),
    "1C9": (2, 9),

    "2C1": (2, 1),
    "2C2": (2, 2),
    "2C3": (2, 3),
    "2C4": (2, 4),
    "2C5": (2, 5),
    "2C6": (2, 6),
    "2C7": (2, 7),
    "2C8": (2, 8),
    "2C9": (2, 9),

    "3C1": (2, 1),
    "3C2": (2, 2),
    "3C3": (2, 3),
    "3C4": (2, 4),
    "3C5": (2, 5),
    "3C6": (2, 6),
    "3C7": (2, 7),
    "3C8": (2, 8),
    "3C9": (2, 9),

    "4C1": (2, 1),
    "4C2": (2, 2),
    "4C3": (2, 3),
    "4C4": (2, 4),
    "4C5": (2, 5),
    "4C6": (2, 6),
    "4C7": (2, 7),
    "4C8": (2, 8),
    "4C9": (2, 9),

    #Dots
    "1D1": (3, 1),
    "1D2": (3, 2),
    "1D3": (3, 3),
    "1D4": (3, 4),
    "1D5": (3, 5),
    "1D6": (3, 6),
    "1D7": (3, 7),
    "1D8": (3, 8),
    "1D9": (3, 9),

    "2D1": (3, 1),
    "2D2": (3, 2),
    "2D3": (3, 3),
    "2D4": (3, 4),
    "2D5": (3, 5),
    "2D6": (3, 6),
    "2D7": (3, 7),
    "2D8": (3, 8),
    "2D9": (3, 9),

    "3D1": (3, 1),
    "3D2": (3, 2),
    "3D3": (3, 3),
    "3D4": (3, 4),
    "3D5": (3, 5),
    "3D6": (3, 6),
    "3D7": (3, 7),
    "3D8": (3, 8),
    "3D9": (3, 9),

    "4D1": (3, 1),
    "4D2": (3, 2),
    "4D3": (3, 3),
    "4D4": (3, 4),
    "4D5": (3, 5),
    "4D6": (3, 6),
    "4D7": (3, 7),
    "4D8": (3, 8),
    "4D9": (3, 9),

    #Winds
    "1North": (4, 1),
    "1East": (4, 2),
    "1South": (4, 3),
    "1West": (4, 4),

    "2North": (4, 1),
    "2East": (4, 2),
    "2South": (4, 3),
    "2West": (4, 4),

    "3North": (4, 1),
    "3East": (4, 2),
    "3South": (4, 3),
    "3West": (4, 4),

    "4North": (4, 1),
    "4East": (4, 2),
    "4South": (4, 3),
    "4West": (4, 4),

    #Dragons
    "1Red": (5, 1),
    "1Green": (5, 2),
    "1White": (5, 3),

    "2Red": (5, 1),
    "2Green": (5, 2),
    "2White": (5, 3),

    "3Red": (5, 1),
    "3Green": (5, 2),
    "3White": (5, 3),

    "4Red": (5, 1),
    "4Green": (5, 2),
    "4White": (5, 3),

    #Seasons
    "Spring": (6, 1),
    "Summer": (6, 2),
    "Autumn": (6, 3),
    "Winter": (6, 4),

    #Gentelmen
    "Plum": (7, 1),
    "Orchid": (7, 2),
    "Chrysantemum": (7, 3),
    "WhiteLotus": (7, 4)
    }

def zasady_gry(): 
    LOGGING_INFO("zasady_gry")
    print("Mahjong to gra popularna w całej Azji wschodniej. Występują drobne róznice w zasadach i zestawach płytek między poszczególnymi państwami, ale esencja pozostaje ta sama.",
    "Ostatnio jej popularność na zachodzie również rośnie i powstają kolejne wersje. Ten program pozwala grać w mahjonga. Każdy ruch zaczyna się dobraniem nowej płytki i kończy wyrzuceniem innej.",
    "Aby wygrać musisz uporządkować swoje płytki w zestawy pong, komg, chow i para.",
    "Pong: trzy identyczne (XXX). Kong: cztery identyczne (XXXX). Chow: trzy po kolei (XYZ). Para: dwa identyczne(XX)."
    "Parę można mieć tylko jedną jeśli pozostałe układy to pong i chow. Jeśli występuje kong pary muszą być dwie. Jeśli występują dwa kongi nie trzeba mieć par. Przy trzech kong jedna para będzie potrzebna.",
    "Zawołania: możesz zamiast losowej płytki dobrać płytkę wyrzuconą przez innego gracza wołając pong, kong, chi lub he.",
    "Zawołanie pong: od dowolnego gracza, do układu pong (XX + X)",
    "Zawołanie kong: od dowolnego gracza, do układu kong (XXX + X)",
    "Zawołanie chi: od poprzedzającego gracza, do układu Chow (XY + Z), (XZ + Y), (YZ + X)",
    "Zawołanie he: od dowolnego gracza do dowolnego układu, jeśli ta ostatnia płytka pozwala na zwycięstwo.")

def dobranie(deck, handx):  #działa
    '''
    Funkcja dobierania: musi dawać graczowi jeden losowy element z zestawu płytek i jednocześnie usuwać go z zestawu płytek (gracz + 1, deck - 1)
    Wciąga: deck, handx, ostatnia wyrzucona
    Zwraca: deck, handx, ostatnia wyrzucona
    '''
    LOGGING_INFO("dobranie")
    key = random.choice(list(deck.keys()))
    handx[key] = deck.pop(key)
    return deck, handx

def rozdanie(hand1, hand2, hand3, hand4, deck): #działa
    '''
    Funkcja początkowego rozdania: rozdaje graczom odpowiednią ilość płytek na początek.
    Wciąga: deck, hand1, hand2, hand3, hand4
    Zwraca: deck, hand1, hand2, hand3, hand4
    '''
    LOGGING_INFO("rozdanie")
    for i in range(16):
        deck, hand1 = dobranie(deck, hand1)
        deck, hand2 = dobranie(deck, hand2)
        deck, hand3 = dobranie(deck, hand3)
        deck, hand4 = dobranie(deck, hand4)
    return hand1, hand2, hand3, hand4, deck

def order(handx): #działa
    '''
    Funkcja porządkowania: gra musi samodzielnie porządkować płytki gracza według typów, wartościami po kolei
    Wciąga: handx
    Zwraca: handx(uporządkowane)
    '''
    LOGGING_INFO("order")
    sorted_items = sorted(handx.items(), key=lambda item: item[1])
    return dict(sorted_items)

def kwiatki(handx, flowerx, deck): #działa
    '''
    Funkcja kwiatków: gra musi natychmiast po dobraniu kwiatka rozpoznawać go i dodawać go do zestawu kwiatków gracza, i jednosześnie dobrać dla gracza nową płytkę z zestawu płytek
    Wciąga: handx, flowerx, deck
    Zwraca: handx, flowerx, deck
    '''
    LOGGING_INFO("kwiatki")
    while any(t[0] in (6,7) for t in handx.values()):
        for key, (tile_type, tile_value) in list(handx.items()):
            if tile_type in (6,7):
                flowerx[key] = handx.pop(key)
                deck, handx = dobranie(deck, handx)
                break

    return handx, flowerx, deck

def ruch(Game, ostatnia_wyrzucona, current_player, hand1, hand2, hand3, hand4, flower1, flower2, flower3, flower4, table1, table2, table3, table4, big_table, deck, call):
    LOGGING_INFO("ruch")
    chi = 0
    if current_player == 1:
        if call == 0:
            current_player, hand1, ostatnia_wyrzucona, table1, chi = eat(current_player, hand1, ostatnia_wyrzucona, table1, chi)
            if chi == 0:
                deck, hand1 = dobranie(deck, hand1)
        winner = win(hand1)
        if winner == 0:
            print(f"Płytki odrzucone: {big_table}\nOstatnia odrzucona płytka: {ostatnia_wyrzucona}\n\nOdkryte płytki gracza 2: {table2}\nKwiatki gracza 2: {flower2}\n\nOdkryte płytki gracza 3: {table3}\nKwiatki gracza 3: {flower3}\n\nOdkryte płytki gracza 4: {table4}\nKwiatki gracza 4: {flower4}\n\nTwoje odkryte płytki: {table1}\nTwoje kwiatki: {flower1}\nTwoje płytki: {dict(list(hand1.items())[:-1])}\nYour newest tile: {next(reversed(hand1.items()))}")
            hand1 = order(hand1)
            x = 1
            while x == 1:
                discard = input("Which tile do you want to discard? ")
                if discard in hand1:
                    if ostatnia_wyrzucona:
                        last_key = list(ostatnia_wyrzucona.keys())[0]
                        big_table[last_key] = ostatnia_wyrzucona.pop(last_key)
                        ostatnia_wyrzucona = {}
                    ostatnia_wyrzucona[discard] = hand1.pop(discard)
                    x = 0
                else:
                    print("You do not have that tile.")
        else:
             hand1 = order(hand1)
             print(f"Wygrałeś! Oto twoja ręka: {hand1}")
             Game = False
    elif current_player == 2:
        if call == 0:
            current_player, hand2, ostatnia_wyrzucona, table2, chi = eat(current_player, hand2, ostatnia_wyrzucona, table2, chi)
            if chi == 0:
                deck, hand2 = dobranie(deck, hand2)
        winner = win(hand2)
        if winner == 0:
            hand2, big_table, ostatnia_wyrzucona = bot_move(hand2, big_table, ostatnia_wyrzucona)
            print(f"Gracz 2 wyrzucił: {ostatnia_wyrzucona}")
        else:
            hand2 = order(hand4)
            print(f"Gracz 2 wygrywa grę! Oto jego ręka: {hand2}\n i jego odkryte układy na stole: {table2}")
            Game = False
    elif current_player == 3:
        if call == 0:
            current_player, hand3, ostatnia_wyrzucona, table3, chi = eat(current_player, hand3, ostatnia_wyrzucona, table3, chi)
            if chi == 0:
                deck, hand3 = dobranie(deck, hand3)
        winner = win(hand3)
        if winner == 0:
            hand3, big_table, ostatnia_wyrzucona = bot_move(hand3, big_table, ostatnia_wyrzucona)
            print(f"Gracz 3 wyrzucił: {ostatnia_wyrzucona}")
        else:
            hand3 = order(hand3)
            print(f"Gracz 3 wygrywa grę! Oto jego ręka: {hand3}\n i jego odkryte układy na stole: {table3}")
            Game = False
    elif current_player == 4:
        if call == 0:
            current_player, hand4, ostatnia_wyrzucona, table4, chi = eat(current_player, hand4, ostatnia_wyrzucona, table4, chi)
            if chi == 0:
                deck, hand4 = dobranie(deck, hand4)
        winner = win(hand4)
        if winner == 0:
            hand4, big_table, ostatnia_wyrzucona = bot_move(hand4, big_table, ostatnia_wyrzucona)
            print(f"Gracz 4 wyrzucił: {ostatnia_wyrzucona}")
        else:
            hand4 = order(hand4)
            print(f"Gracz 4 wygrywa grę! Oto jego ręka: {hand4}\n i jego odkryte układy na stole: {table4}")
            Game = False
    return Game, ostatnia_wyrzucona, current_player, hand1, hand2, hand3, hand4, flower1, flower2, flower3, flower4, table1, table2, table3, table4, big_table, deck

def zawołania(Game, hand1, hand2, hand3, hand4, table1, table2, table3, table4, ostatnia_wyrzucona, current_player, previous_player, call):
    """
    Funkcja sprawdzająca, czy któryś z graczy może zawołać PONG, KONG lub HE.
    hands: lista słowników [hand1, hand2, hand3, hand4]
    tables: lista słowników [table1, table2, table3, table4]
    ostatnia_wyrzucona: słownik zawierający ostatnią wyrzuconą płytkę
    current_player: int, kto wykonuje ruch
    previous_player: int, kto był poprzednim graczem
    Zwraca: hands, tables, ostatnia_wyrzucona, current_player
    """
    call = 0
    LOGGING_INFO("zawołania")
    if not ostatnia_wyrzucona:
        return Game, hand1, hand2, hand3, hand4, table1, table2, table3, table4, ostatnia_wyrzucona, current_player, previous_player, call

    tile_name, tile_info = list(ostatnia_wyrzucona.items())[0]
    tile_type, tile_value = tile_info

    hands = [hand1, hand2, hand3, hand4]
    tables = [table1, table2, table3, table4]
    for idx, hand in enumerate(hands):
        player_number = idx + 1
        if player_number == previous_player:
            continue  # pomiń gracza, który wyrzucił ostatnią płytkę

        same_tiles = [k for k, v in hand.items() if v == tile_info]

    # PONG: 2 w ręce + 1 wyrzucona
        if len(same_tiles) >= 2:
            if player_number == 1:
                if current_player != 1:
                    ans = input(f"Możesz zawołać PONG na {tile_name}. Jeśli chcesz to zrobić wpisz 't': ")
                    if ans.lower() == "t":
                        pong_tiles = same_tiles[:2] + [tile_name]
                        for t in same_tiles[:2]:
                            hand.pop(t)
                        for t in pong_tiles:
                            tables[idx][t] = tile_info
                        ostatnia_wyrzucona.clear()
                        print(f"Pong utworzony: {pong_tiles}")
                        call = 1
                        hand1, hand2, hand3, hand4 = hands
                        table1, table2, table3, table4 = tables
                        return Game, hand1, hand2, hand3, hand4, table1, table2, table3, table4, ostatnia_wyrzucona, current_player, previous_player, call
            else:  # bot
                if random.random() < 0.7:
                    pong_tiles = same_tiles[:2] + [tile_name]
                    for t in same_tiles[:2]:
                        hand.pop(t)
                    for t in pong_tiles:
                        tables[idx][t] = tile_info
                    ostatnia_wyrzucona.clear()
                    print(f"Bot {player_number} zawołał PONG: {pong_tiles}")
                    call = 1
                    hand1, hand2, hand3, hand4 = hands
                    table1, table2, table3, table4 = tables
                    return Game, hand1, hand2, hand3, hand4, table1, table2, table3, table4, ostatnia_wyrzucona, current_player, previous_player, call

        # KONG: 3 w ręce + 1 wyrzucona
        if len(same_tiles) >= 3:
            if player_number == 1:
                if current_player != 1:
                    ans = input(f"Możesz zawołać KONG na {tile_name}. Jeśli chcesz to zrobić wpisz 't': ")
                    if ans.lower() == "t":
                        kong_tiles = same_tiles[:3] + [tile_name]
                        for t in same_tiles[:3]:
                            hand.pop(t)
                        for t in kong_tiles:
                            tables[idx][t] = tile_info
                        ostatnia_wyrzucona.clear()
                        print(f"Kong utworzony: {kong_tiles}")
                        call = 1
                        hand1, hand2, hand3, hand4 = hands
                        table1, table2, table3, table4 = tables
                        return Game, hand1, hand2, hand3, hand4, table1, table2, table3, table4, ostatnia_wyrzucona, current_player, previous_player, call
            else:
                if random.random() < 0.7:
                    kong_tiles = same_tiles[:3] + [tile_name]
                    for t in same_tiles[:3]:
                        hand.pop(t)
                    for t in kong_tiles:
                        tables[idx][t] = tile_info
                    ostatnia_wyrzucona.clear()
                    print(f"Bot {player_number} zawołał KONG: {kong_tiles}")
                    call = 1
                    hand1, hand2, hand3, hand4 = hands
                    table1, table2, table3, table4 = tables
                    return Game, hand1, hand2, hand3, hand4, table1, table2, table3, table4, ostatnia_wyrzucona, current_player, previous_player, call

        # HE: jeśli ręka pozwala na wygraną po dodaniu ostatniej wyrzuconej
        temp_hand = hand.copy()
        temp_hand[tile_name] = tile_info
        if win(temp_hand):
            print(f"Gracz {idx+1} zawołał HE i wygrywa!")
            current_player = idx+1
            hand[tile_name] = tile_info
            if current_player == 1:
                hand1 = order(hand1)
                print(f"Twoja ręka: {hand1}")
            elif current_player == 2:
                hand2 = order(hand2)
                print(f"Ręka gracza 2: {hand2}")
            elif current_player == 3:
                hand3 = order(hand3)
                print(f"Ręka gracza 3: {hand3}")
            elif current_player == 4:
                hand4 = order(hand4)
                print(f"Ręka gracza 4: {hand4}")
            Game = False
            return Game, hand1, hand2, hand3, hand4, table1, table2, table3, table4, ostatnia_wyrzucona, current_player, previous_player, call

    # nikt nie woła
    return Game, hand1, hand2, hand3, hand4, table1, table2, table3, table4, ostatnia_wyrzucona, current_player, previous_player, call

def bot_move(handx, big_table, ostatnia_wyrzucona):
    """
    Strategia bota do wyrzucania płytek:
    1. Wyrzuca płytki nienależące do żadnego pełnego układu.
    2. Jeśli brak: wyrzuca płytki z par (jeśli jest więcej niż jedna para identycznych).
    3. Jeśli brak: dowolną płytkę.
    """
    LOGGING_INFO("bot_move")
    big_table.update(ostatnia_wyrzucona)
    full_seqs, partial_seqs = sequences(handx)
    # Płytki należące do pełnych układów
    tiles_in_full = {tile for seq in full_seqs for tile in seq}
    # Luźne płytki (nie w pełnych układach)
    loose_tiles = [tile for tile in handx if tile not in tiles_in_full]
    if loose_tiles:
        discard = random.choice(loose_tiles)
    else:
        # Step 2: sprawdź pary w partial_sequences
        pairs = [p for p in partial_seqs if len(p) == 2]
        if len(pairs) > 1:
            # więcej niż jedna para -> wyrzucamy losową płytkę z losowej pary
            pair_choice = random.choice(pairs)
            discard = random.choice(pair_choice)
        else:
            # Step 3: fallback - dowolna płytka
            discard = random.choice(list(handx.keys()))
    # Wyrzucenie płytki
    x = handx.pop(discard)
    ostatnia_wyrzucona.clear()
    ostatnia_wyrzucona[discard] = x

    return handx, big_table, ostatnia_wyrzucona
  
def sequences(handx):
    """
    Funkcja znajdowania układów w płytkach na ręce
    Wciąga: handx (dict: tile_code -> (suit, value))
    Zwraca: tuple (full_sequences, partial_sequences)
        full_sequences: list of lists (triplet, kong, sequence)
        partial_sequences: list of lists (pair)
    """
    LOGGING_INFO("sequences")
    tiles = {}
    for tile_code, (suit, value) in handx.items():
        key = (suit, value)
        if key not in tiles:
            tiles[key] = []
        tiles[key].append(tile_code)
    suits = {}
    honors = {}
    for (suit, value), codes in tiles.items():
        if suit in (1, 2, 3):
            suits.setdefault(suit, {})[value] = codes
        else:
            honors.setdefault(suit, {})[value] = codes
    full_sequences = []
    partial_sequences = []
    # IDENTYCZNE (triplet i kong)
    for group in list(suits.values()) + list(honors.values()):
        for codes in group.values():
            if len(codes) == 2:
                partial_sequences.append(codes[:2])
            elif len(codes) == 3:
                full_sequences.append(codes[:3])
            elif len(codes) == 4:
                full_sequences.append(codes[:4])
    # SEKWENCJE (x, x+1, x+2) tylko w kolorach
    for group in suits.values():
        values = sorted(group.keys())
        for v in values:
            if v + 1 in group and v + 2 in group:
                full_sequences.append([
                    group[v][0],
                    group[v + 1][0],
                    group[v + 2][0]])

    return full_sequences, partial_sequences

def eat(current_player, handx, ostatnia_wyrzucona, tablex, chi):
    """
    Funkcja sprawdzająca czy gracz może zawołać chi
    Wciąga: handx (słownik), ostatnia_wyrzucona (słownik), chi
    Zwraca: handx, ostatnia_wyrzucona, chi(int) (0 - nie można, 1 - można)
    """
    LOGGING_INFO("eat")
    check = {}
    for key, (type_, value) in ostatnia_wyrzucona.items():
        if type_ not in (1, 2, 3):
            return current_player, handx, ostatnia_wyrzucona, tablex, 0
        check[key] = (type_, value)
    for k, (t, v) in handx.items():
        if t in [type_ for _, (type_, _) in ostatnia_wyrzucona.items()]:
            check[k] = (t, v)
    vals = {v for _, v in check.values()}
    for val in vals:
        if (val + 1 in vals) and (val + 2 in vals):
            if current_player == 1:
                tiles_to_chi = [k for k, (t, v) in check.items() if v in (val, val+1, val+2)]
                q = input(f"Możesz zawołać CHI dla kafelek {tiles_to_chi}.Jeśli chcesz to zrobić wpisz 't' ")
            else:
                q = "t"
            if q.lower() == "t":
                for v_seq in (val, val+1, val+2):
                    for k, (t, v) in list(check.items()):
                        if v == v_seq:
                            tablex[k] = (t, v)
                            if k in handx:
                                handx.pop(k)
                            if k in ostatnia_wyrzucona:
                                del ostatnia_wyrzucona[k]
                            break  # bierzemy tylko jedną płytkę dla tej wartości
                return current_player, handx, ostatnia_wyrzucona, tablex, 1
            else:
                break
    return current_player, handx, ostatnia_wyrzucona, tablex, 0

def win(handx):
    """
    Sprawdza rękę i orzeka o zwycięstwie.
    Dopuszcza tylko jedną parę, chyba że na ręce jest kong.
    Nie uwzględnia prawie układów.
    Zwraca: int (0 - brak wygranej, 1 - wygrana)
    """
    LOGGING_INFO("win")
    full_sequences, partial_sequences = sequences(handx)
    tiles_in_full = set(tile for seq in full_sequences for tile in seq)
    loose_tiles = [tile for tile in handx if tile not in tiles_in_full]
    pairs = [p for p in partial_sequences if len(p) == 2]
    kongs = [seq for seq in full_sequences if len(seq) == 4]
    if not loose_tiles:
        if len(pairs) <= 1 or kongs:
            return 1
    return 0

def main(tiles):
    LOGGING_INFO("main")
    #tworzymy wszystkie zmienne lokalne
    deck = tiles.copy() #talia wszystkich płytek, resetowana za pomocą słownika tiles jeśli po zakończeniu rozgrywki gracz chce zagrać znowu.
    hand1 = {} #słowniki na płytki "na ręce" dla każdego gracza
    hand2 = {}
    hand3 = {}
    hand4 = {}
    flower1 = {} #słowniki na kwiatki odłożone na bok dla każdego gracza
    flower2 = {}
    flower3 = {}
    flower4 = {}
    table1 = {} #słowniki na płytki zagrane na stół po zawołaniu pong, kong lub chi dla każdego gracza
    table2 = {}
    table3 = {}
    table4 = {}
    ostatnia_wyrzucona = {} #słownik na ostatnią wyrzuconą płytkę, którą można zabrać wołając pong, kong lub chi. Może mieć maksymalnie jedną.
    big_table = {} #słownik na wszystkie wcześniej wyrzucone płytki. Zostają tutaj przerzucone WYŁĄCZNIE ze słownika ostatnia_wyrzucona
    current_player = random.randint(1, 4) #aktualny gracz wykonujący ruch, na początku losowany
    previous_player = current_player -1
    if previous_player == 0:
        previous_player = 4
    Game = True
    #Przygotowanie do gry: Wyświetlenie zasad i rozdanie płytek.
    zasady_gry()
    hand1, hand2, hand3, hand4, deck = rozdanie(hand1, hand2, hand3, hand4, deck)    # tu znów brak przypisań, więc stan Ci się nie zmieni-done
    hand1 = order(hand1)
    hand1, flower1, deck = kwiatki(hand1, flower1, deck)
    hand2, flower2, deck = kwiatki(hand2, flower2, deck)
    hand3, flower3, deck = kwiatki(hand3, flower3, deck)
    hand4, flower4, deck = kwiatki(hand4, flower4, deck)
    #W tym momencie wszystko jest gotowe do gry
    while Game == True:
        if deck:
            call = 0
            Game, hand1, hand2, hand3, hand4, table1, table2, table3, table4, ostatnia_wyrzucona, current_player, previous_player, call = zawołania(Game, hand1, hand2, hand3, hand4, table1, table2, table3, table4, ostatnia_wyrzucona, current_player, previous_player, call)
            if Game == False:
                break
            Game, ostatnia_wyrzucona, current_player, hand1, hand2, hand3, hand4, flower1, flower2, flower3, flower4, table1, table2, table3, table4, big_table, deck = ruch(Game, ostatnia_wyrzucona, current_player, hand1, hand2, hand3, hand4, flower1, flower2, flower3, flower4, table1, table2, table3, table4, big_table, deck, call)
            previous_player = current_player
            if current_player == 4:
                current_player = 1
            else:
                current_player += 1
        else:
            print("Skończyły się płytki! Koniec gry, nikt nie wygrał.")
            Game = False

if __name__ == '__main__':
    logging.basicConfig(filename='mahjong.log', level=LOG_LEVEL)
    main(tiles)

