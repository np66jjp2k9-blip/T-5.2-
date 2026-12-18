#coding: cp1257

import random # Loon juhuslike väärtuste mooduli

kasutajad = [] # Kasutaja nimede list
paroolid = [] # Paroolide list

def salasõna():
    """Genereerib 12 märgi pikkuse juhusliku parooli"""

    numbrid = "0123456789" # Määran kasutatavad numbrid
    väikesed = "abcdefghijklmnopqrstuvwxyz" # Määran väikesed tähed
    suured = väikesed.upper() # Muudan tähed suureks
    erimärgid = "!_#%*+-" # Määran erimärgid
    
    kõik = numbrid + väikesed + suured + erimärgid # Ühendan omavahel kõik väärtused

    sala = [random.choice(numbrid), random.choice(väikesed), random.choice(suured), random.choice(erimärgid)] # Valin igast grupist ühe märgi

    for i in range(8): # Kordan tsüklit 8 korda
        sala.append(random.choice(kõik)) # Lisan juhusliku märgi listi

    random.shuffle(sala) # Segan märkide järjekorra
    return "".join(sala) # Ühendan märgid ja tagastan parooli

def parooli_kontroll(parool): # Loon parooli kontrollimise funktsiooni 
    """Kontrollib parooli ja tagastab puuduvad nõuded"""

    puuduvad = [] # Loon puuduvate nõuete listi
    number = False # Numbri algväärtus 
    väiketäht = False # Väikese tähe algväärtus
    suurtäht = False # Suure tähe algväärtus
    erimärk = False # Erimärgi algväärtus

    for märk in parool: # Kontrollin parooli märkide kaupa 
        if märk.isdigit(): # Kontrollin numbri olemasolu
            number = True 
        
        if märk.islower(): # Kontrollin väikest tähte
            väiketäht = True
        
        if märk.isupper(): # Kontrollin suurt tähte 
            suurtäht = True

        if not märk.isalnum() and not märk.isspace(): # Kontrollin erimärki 
            erimärk = True 

    if not number: # Kui number puudub
        puuduvad.append("number") # Lisan puuduva nõude listi 

    if not väiketäht: # Kui väike täht puudub
        puuduvad.append("väike täht") # Lisan puuduva nõude listi

    if not suurtäht: # Kui suur täht puudub
        puuduvad.append("suur täht") # Lisan puuduva nõude listi

    if not erimärk: # Kui puudub erimärk
        puuduvad.append("erimärk") # Lisan puuduva nõude listi

    return puuduvad # Tagastan puuduvate nõuete listi 

def uus_parool(): # Loon uue parooli sisestamise  funktsiooni
    """Küsib parooli seni, kuni see vastab nõuetele"""

    while True: # Kordan parooli küsimist
        parool = input("Sisesta uus parool => ") # Küsin kasutajalt parooli
        puuduvad = parooli_kontroll(parool) # Kontrollin parooli nõudeid

        if len(puuduvad) == 0: # Kontrollib kas kõik nõuded on täidetud
            return parool # Tagastan sobiva parooli 

        print("Paroolis puudub:", ", ".join(puuduvad)) # Kuvan puuduvad nõuded

def registreerimine(): # Loon registreerimise funktsiooni 

    while True: # Kordan kasutajanime küsimist
        nimi = input("Sisesta kaustajanimi => ").strip() # Küsin kasutaja nime 

        if nimi == "": # Kontrollin kas nimi on tühi 
            print("Kasutajanimi ei tohi olla tühi!") # Kuvan veateate 

        elif nimi in kasutajad: # Kontrollin nime olemas olu listis

