from Auto import Auto

def beolvasas():
    file=open("auto.txt", "r", encoding="UTF-8")
    file.readline()
    autok=file.readlines()
    file.close()
    return autok

def flotta(autok):
    flotta=len(autok)
    print("III/Flotta")
    print(f"\tAz autók száma: {flotta}")

def peldanyositas(autok):
    peldanyautok=[]
    print("III/Legfiatalabb")
    i=0
    while i<len(autok):
        sor=autok[i].strip().split("$")
        auto=Auto(sor[0],int(sor[1]))
        peldanyautok.append(auto)
        i+=1
    return peldanyautok

def legfiatalabb(peldanyautok):
    i=0
    legfiatalabb=0
    while i<len(peldanyautok):
        if peldanyautok[legfiatalabb].gyartasi_ev < peldanyautok[i].gyartasi_ev:
            legfiatalabb=i
        i+=1
    print(f"\tA legfiatalabb autó: {peldanyautok[legfiatalabb].marka}({peldanyautok[legfiatalabb].gyartasi_ev})")

def atlag(peldanyautok):
    print("III/Átlag kor")
    osszesen=0
    for auto in peldanyautok:
        kor=2023-auto.gyartasi_ev
        osszesen+=kor
    atlag=osszesen/len(peldanyautok)
    print(f"\tAz autók átlagos kora: {atlag:.2f} év")