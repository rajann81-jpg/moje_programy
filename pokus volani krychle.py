from turtle import color


def spocitej_krychli(a):
    objem = a **3
    return objem
 


def spocitej_kvadr(a,b,c):
    objem = a*b*c
    return objem


    
def spocitej_jehlan(a,v):
    objem = (a**2*v)/3
    return objem

    
def spocitej_kuzel(r,v):
    objem = (3.14*r**2)*v/3
    return objem
    
    
def spocitej_koule(r):
    objem = (4/3)*3.14*r**3
    return objem


volba=int(input("zadejte teleso (1-krychle, 2-kvadr, 3-jehlan, 4-kuzel, 5-koule):"))
while volba in (1,2,3,4,5):
    if volba == 1:
        a = int(input("delka strany krychle: "))
        print(spocitej_krychli(a))
    elif volba == 2:
        a,b,c = int(input("zadej stranu a")),int(input("zadejte stranu b")),int(input("zadejte stranu c"))
        print("objem kvadru je",spocitej_kvadr(a,b,c))
    elif volba == 3:
        a = int(input("zadejte delku strany podstavy:"))
        v = int(input("zadejte vysku jehlanu:"))
        print("objem jehlanu je",spocitej_jehlan(a,v))
    elif volba == 4:
        r = int(input("zadejte polomer podstavy:"))
        v = int(input("zadejte vysku kuzelu:"))
        print("objem kuzelu je:",spocitej_kuzel(r,v))
    elif volba == 5:
        r = int(input("zadejte polomer koule:"))
        print("objem koule je",spocitej_koule(r))
    else:
        print ("Neznámé těleso!")


