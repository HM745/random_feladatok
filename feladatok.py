import random

def elso_feldat(x):
    veletlen_lista = []
    for i in range(x):
        veletlen_szam = random.randint(120000, 3000000)
        veletlen_lista.append(veletlen_szam)
    db = 0
    for szam in veletlen_lista:
        if szam < 500000:
            db +=1
    print(veletlen_lista)
    return print(f"Ennyi család él alatt:{db}")

def masodik_feladat(x):
    adatok = []
    for i in range(x):
        veletlen_szam = random.randint(50,70)
        adatok.append(veletlen_szam)
    db = 0 
    for i in adatok:
        if i <= 60:
            db +=1
    szazalek =(db / x)*100
    print(adatok)
    return print(f"Ennyi úszó teljesítette a távot a megadott időben: {db} és ennyi százalék: {szazalek}")

def harmadik_feladat():
    osszeg = 0
    for i in range(5):
        bekeres = int(input("Írj be 5 egész számot!"))
        osszeg += bekeres
    return print(f"Az összeg: {osszeg}")

def negyedik_feladat():
    szoveg = ""
    for i in range(5):
        bekeres = input("Írj be 5 szót")
        szoveg += bekeres
    return print(f"Az összefüzött szöveg: {szoveg}")

def otodik_feladat():
    szamok = []
    for i in range(5):
        bekeres = float(input("Írj be egy valós számot:"))
        szamok.append(bekeres)
        min_hely = szamok[0]
        for i in szamok:
            if i < min_hely:
                min_hely = i
    return print(f"Legkisebb szám: {min_hely}")