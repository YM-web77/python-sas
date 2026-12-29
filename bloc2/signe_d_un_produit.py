fNum = int(input("Premier nombre : "))
sNum = int(input("Deuxième  nombre : "))

if fNum == 0 or sNum == 0:
    print("Null product")
else:
    if (fNum > 0 and sNum > 0) or (fNum < 0 and sNum < 0):
        print("positif")
    else :
        print("négatif")