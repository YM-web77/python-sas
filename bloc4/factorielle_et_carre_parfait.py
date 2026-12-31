def factorielle(n):
    resault = 1
    for i in range(1, n+1):
       resault *= i
       #print(resault)
       
    return resault

print(factorielle(5))



def est_carre_parfait(nombre):
    for i in range(0, nombre+1):
        if i * i == nombre : 
            return True
        else :
            return False

print(est_carre_parfait(25))