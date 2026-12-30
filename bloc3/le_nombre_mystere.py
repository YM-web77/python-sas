secNum = 37
counter = 0

while True :
    num = int(input("Ton nombre : "))
    counter += 1
    if secNum == num :
        print(f"Bravo, trouvé en {counter} essais")
        break
    elif secNum > num :
        print("Trop petit")
    else : 
        print("Trop grand")