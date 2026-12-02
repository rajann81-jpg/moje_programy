print ("ahoj vita te program na vypocet objemu teles")
pokracovat="ano"
while pokracovat in ("ano","a","Yes","y","j","no","n","ne"):
    file = input("zadej typ tělesa (krychle,kvadr, jehlan, kuzel, koule): ")
    file=file. lower()
    if file not in ["krychle","kvadr","jehlan","kuzel","koule"]:
        print ("mas tam preklep zedejte to prosim znovu")
    if file == "krychle":
        a=float(input("zadej délku strany krychle:"))
        objem = a**3
        print("objem tvoji krychle se stranou", a, "je:", objem, "m3") 
    elif file == "kvadr":
        a=float(input("zadejte stranu a:"))
        b=float(input("zadejte stranu b:"))
        c=float(input("zadejte stranu c:"))
        objem = a*b*c
        print ("objem tveho kvadru se stranamy",a,b,c,"je",objem,"m3")
    elif file == "jehlan":
        a=float(input("zadej délku strany jehlanu:"))
        v=float(input("zadej výšku jehlanu:"))
        objem = (a**2*v)/3
        print ("objem tveho jehlanu se stranou",a,"a výškou",v,"je",objem,"m3")
    elif file == "kuzel":
        r=float(input("zadejte poloměr podstavy r:"))
        v=float(input("zadejte výšku kuzelu v:"))
        objem = (3.14*r**2)*v/3
        print("objem tveho kuzelu s poloměrem",r,"a výškou",v,"je",objem,"m3")
    elif file =="koule":
        r=float(input("zadej poloměr:"))
        objem = (4/3)*3.14*r**3
        print("objem tvé koule je",objem,"m3") 
    else:
        print("Neznámé těleso!")
        pokracovat=input("chcete pokračovat? (ano/ne): ")
    if pokracovat.lower() == "ne":
        print ("děkujeme za využití našeho programu")
        break

