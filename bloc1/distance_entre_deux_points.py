import math

x1 = float(input("x1 : "))
y1 = float(input("y1 : "))
x2 = float(input("x2 : "))
y2 = float(input("y2 : "))



corner = (x1 - x2)**2 + (y1 - y2)**2
distance = math.sqrt(corner)

print(f"Distance : {distance:.2f}")