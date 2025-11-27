import random

def sorsolas():
    i=0
    szamok=[]
    while i<5:
        szam=random.randint(1,90)
        szamok.append(szam)
        i+=1
    return szamok

def kiiras(szamok):
    print("II/A, B, C:")
    print(f"\t{szamok[0]}; {szamok[1]}; {szamok[2]}; {szamok[3]}; {szamok[4]}")

def egyjegyuek_szama(szamok):
    egyjegyu=0
    for szam in szamok:
        if len(str(szam))==1:
            egyjegyu+=1
    return egyjegyu

def konzol_kiir(egyjegyu):
    print("II/D, E")
    print(f"\tAz egyjegyűek száma: {egyjegyu}")

def file_kiir(egyjegyu):
    file=open("szamok.txt", "w", -1, "UTF-8")
    file.write(f"II/D, E\n\tAz egyjegyűek száma: {egyjegyu}")
