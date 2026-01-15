"""
1. feladat – Szelekció (if-elif-else)
Feladat: Írj egy programot, ami bekér egy egész számot, majd kiírja, hogy pozitív páros, pozitív
páratlan, negatív páros, negatív páratlan, vagy nulla.
"""

szam = int(input("Kérlek adj meg egy egyész számot: "))

if szam == 0:
    print("A megadott szám a 0")
elif szam % 2 == 0:
    if szam > 0:
        print("A szám pozitív páros szám")
    else:
        print("A szám negatív páros szám")
elif szam % 2 == 1:
    if szam < 0:
        print("A szám negatív páratlan szám")
    else:
        print("A szám pozitív páratlan szám")