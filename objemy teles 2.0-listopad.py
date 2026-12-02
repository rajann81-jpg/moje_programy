import math
def kvádr (a,b,c):
    objem =a*b*c
    return objem
def krychle (a):
    objem =a**3
    return objem
def jehlan (a,v):
    objem = (a**2*v)/3
    return objem
def kužel (r,v):
    objem = (math.pi*r**2)*v/3
    return objem
def koule (r):
    objem = (4/3)*math.pi*r**3
    return objem
def válec (r,v):
    objem = math.pi*v*r**2
    return objem
pokracovat = "ano"
while pokracovat=="ano":
    volba_tělesa = input("jaké těleso chcete počítat? (krychle, kvádr, jehlan, kužel, koule, válec): ")
    volba_tělesa = volba_tělesa.lower()
    if volba_tělesa == "krychle":
        a=float(input("zadejte délku hrany:"))
        print("objem krychle je",krychle(a),"m3")
    elif volba_tělesa == "kvádr":
        a=float(input("zadejte délku:"))
        b=float(input("zadejte šířku:"))
        c=float(input("zadejte výšku:"))
        print("objem kvádru je",kvádr(a,b,c),"m3")
    elif volba_tělesa == "jehlan":
        a=float(input("zadejte délku podstavy:"))
        v=float(input("zadejte výšku tělesa:"))
        print("objem jehlanu je",jehlan(a,v),"m3")
    elif volba_tělesa == "kužel":
        r=float(input("zadejte poloměr podstavy:"))
        v=float(input("zadejte výšku tělesa:"))
        print("objem kužele je",kužel(r,v),"m3")
    elif volba_tělesa == "koule":
        r=float(input("zadejte poloměr koule:"))
        print("objem koule je",koule(r),"m3")
    elif volba_tělesa == "válec":
        r=float(input("zadejte poloměr podstavy:"))
        v=float(input("zadejte výšku tělesa:"))
        print("objem válce je",válec(r,v),"m3")
    else:
        print ("zadej znovu byl tam překlep")
    pokračovat = input("chcete vypočítat další těleso?těleso? (ano/ne): ")

    print ("děkujeme za využití našeho programu")
    break
