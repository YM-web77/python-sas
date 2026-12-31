def calculation(a, b):
    somme = a + b
    different =  a - b
    return somme , different


print(calculation(5, 8))

assert calculation(5, 8) == (13, -3)
print("all right")