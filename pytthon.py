"""
1. feladat – Szelekció (if-elif-else)
Feladat: Írj egy programot, ami bekér egy egész számot, majd kiírja, hogy pozitív páros, pozitív
páratlan, negatív páros, negatív páratlan, vagy nulla.
"""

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

"""

"""
2. feladat – Szelekció + logikai operátorok
Feladat: Kérj be három számot, majd írd ki, hogy mindhárom páros, mindhárom páratlan, vagy
kevert.


lista = []
for i in range(3):
    szam = int(input("Kérek adj meg egy számot: "))
    lista.append(szam)


paros_szam = int(0)
for i in lista:
    if i % 2 ==0:
        paros_szam += 1

if paros_szam == 0:
    print("Mind a három páratlan")
elif paros_szam == 3:
    print("Mind a három páros")
else:
    print("Kevert")

"""

"""
3. feladat – Iteráció (for loop) + lista kezelése
Feladat: Kérj be egy egész számot n, majd generálj egy listát az 1-től n-ig terjedő számokból. Írd ki,
mely számok oszthatók 3-mal, és add össze ezeket.
"""
    
n = int(input("Kérlek adj meg egy egész számot: "))

lista = []
for i in range (1,n+1):
    lista.append(i)
print(lista)

harommal_oszthato = []
for i in lista:
    if i % 3 == 0:
        harommal_oszthato.append(i)
print(f" A következő számok oszthatóak hárommal: {harommal_oszthato}")

osszeg = (0)
for szam in harommal_oszthato:
    osszeg = szam + osszeg

print(f"Összegük: {osszeg}") 
