def prix_course(compteur, heure):

    if heure >= 0 and heure <= 24 :
        if heure >= 20 or heure < 6 :
            return compteur * 1.5
        else : 
            return compteur

print(prix_course(10, 22))