# 1. Juku
# a Kui eesnimi on Juku siis lähme Jukuga kinno. Aga teeme seda nii, kui nimi oli kirjutatud suurtähtedega.
# b Lisa valiku, kus Juku vanuse alusel otsustate mis pilet talle vaja osta. (Tee kontroll, kas sisestatud arv on täisarv)
#     <6 aastad  - tasuta
#     6-14 - lastepilet
#     15-65 - täispilet
#     >65 - sooduspilet
#     <0 ja >100 viga andmetega

nimi=input("Mis su nimi on? ")
if nimi=="JUKU":
    print("Lähme Jukuga kinno!")
    try:
        vanus=int(input("Kui vana sa oled? "))
        if vanus<0 or vanus>100:
            print("Viga andmetega!")
        elif vanus<6:
            print("Pilet on tasuta!")
        elif 6<=vanus<=14:
            print("Osta lastepilet!")
        elif 15<=vanus<=65:
            print("Osta täispilet!")
        else: 
            print("Osta sooduspilet!")
    except:
        print("Viga. Sisesta täisarv!")


# 2 Pinginaabrid
# Küsi kahe inimese nimed. Kui nimed koosnevad ainult tähedest siis  teavita kasutajat, kas nad on täna pinginaabrid või ei mitte.

nimi1 = input("Mis su nimi on?")
nimi2 = input("Mis su sõbra nimi on?")

if nimi1.isalpha() and nimi2.isalpha():
    print("Nimed on korras!")
    if nimi1.upper() == "MARAT" and nimi2.upper() == "MARTIN" or nimi1.upper() == "MARTIN" and nimi2.upper() == "MARAT":
        print("Marat ja Martin on täna pinginaabrid!")
    else:
        print("Ei ole täna pinginaabrid!")
else:
    print("Nimed peavad sisaldama ainult tähti!")
    exit()



# 3 Remont
# Küsi ristkülikukujulise toa seinte pikkused ning arvuta põranda pindala. Küsi kasutajalt remondi tegemise soov,
# kui ta on positiivne, siis küsi kui palju maksab ruutmeeter ja leia põranda vahetamise hind.
# Lisaküsimus: kas ta teeb remonti ise või teeb seda professionaali abiga?
# Kui tegemist on professionaaliga, siis palun arvutage välja, kui palju remont koos tööga maksab.


try:
 pikkus=float(input("Palun sisesta pikkus meetrites!"))
 laius=float(input("Palun sisesta laius meetrites!"))
 if pikkus>0 and laius>0:
    pindala=pikkus*laius
 print("Pindala on",pindala, "ruutmeetrit")
 vastus=input("Kas soovite teha remonti? (jah/ei)") 
 if vastus=="ei":
    print("Väga hästi, alustame!")
    ruutmeeter=float(input("Mis on ruutmeetri hind?"))
    if ruutmeeter>0:
        maatulu=pindala*ruutmeeter
        print("Pikkus on", maatulu, "eurot")
    elif vastus=="ei":
        print("Teeme hiljem!")
except:
    print("Palun sisesta õige info, mis on seotud andmetega!")



# 4 Allahindus
# Leia 30% soodustusega hinna, kui alghind on suurem kui 700

try:

    alghind=int(input("Palju maksab toode?"))
    if alghind >700:
    soodushind = alghind*0.7
    print("soodushind")
else:
    print("Soodust pole!")






# kontroll kas pos või neg arv
try:
    arv=int(input("Sisesta suvaline täisarv: "))
    if arv>0:
        print("Positiivne")
    elif arv<0:
        print("Negatiivne")
    else:
        print("See on =0")
except:
    print("Viga. Sisesta arv!")




