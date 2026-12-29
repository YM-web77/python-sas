prixOnCompteur = float(input("enter le prix dans compteur : "))
hour = int(input("heur (0 a 23) : "))
aPayer = prixOnCompteur * 1.5

if prixOnCompteur < 1 :
    print("erreur")
else:
    print("prix en compteur : " ,prixOnCompteur)

if hour:
    if hour >= 0 and hour < 24 :
        print("Hour : " ,hour)
        if hour >= 20 or hour < 6:
            print(f"a payer :  {aPayer:.2f}")
        else:
            print(f"a payer : {prixOnCompteur:.2f} DH")
    else:
        print("erreur")





