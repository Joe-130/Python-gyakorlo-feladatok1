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
"""



"""
4. feladat – Iteráció + feltételes logika + string kezelés
Feladat: Kérj be egy mondatot, majd számold meg a magánhangzók számát és listázd ki, hogy
melyik magánhangzó hányszor fordul elő.


maganhangzok = ["a","á","e","é","ö","ü","ó","ő","ú","ű","i","í"]
mondat = input("Adj meg egy mondatot: ")
stat = {"a": 0, "á": 0, "e": 0, "é": 0, "i": 0, "í": 0, "o": 0, "ó": 0, "ö": 0, "ő": 0, "u": 0, "ú": 0, "ü": 0, "ű": 0}

for betu in mondat:
    if betu in maganhangzok:
        stat[betu] += 1

print("\n Magánhangzók előfordulása:")
for kulcs, ertek in stat.items():
    if ertek > 0:
        print(f"{kulcs}: {ertek} db")

"""

"""
5. feladat – OOP alapok (kicsit összetettebb)
Feladat: Hozz létre egy Diak osztályt a következőkkel: - Attribútumok:
nev (string), eletkor (int), jegyek (lista int) - Metódusok:
- atlag() – visszaadja a jegyek átlagát
- bemutatkozas() – kiírja: &quot;Szia, [név] vagyok, [életkor] éves.&quot;
- szinten() – visszaadja, hogy a diák Jó, Közepes vagy Gyenge a jegyek átlaga alapján.
"""

class diak:
    
    def __init__(self,nev =(),eletkor = int(), jegyek =[],):
        self.nev = nev
        self.eletkor = eletkor
        self.jegyek = jegyek 


    def bemutat(self):
        print(f"Szia {self.nev} vagyok, {self.eletkor} éves")


    def atlag(self):
        jegyek_osszege = (0)
        for jegy in self.jegyek:
            jegyek_osszege = jegyek_osszege +jegy

        atlagertek = jegyek_osszege / len(self.jegyek)
        if atlagertek < 3:
            szovegesertek = "Gyenge"
        elif atlagertek > 3 and atlagertek < 4:
           szovegesertek = "Közepes"
        else:
           szovegesertek ="Jó"
        return szovegesertek
    
    def atlag_szam(self):
        jegyek_osszege = (0)
        for jegy in self.jegyek:
            jegyek_osszege = jegyek_osszege +jegy

        atlagertek = jegyek_osszege / len(self.jegyek)
        return atlagertek
        
Klara = diak("Klára",16,[3,2,5,4,4])
Bela = diak("Béla",14,[4,3,5,5])

print(Bela.bemutat())
print(Bela.atlag_szam())
print(Bela.atlag())

print(Klara.bemutat())
print(Klara.atlag_szam())
print(Klara.atlag())
        