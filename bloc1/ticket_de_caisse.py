

Article = "cahier"
print(f"Article : {Article}")

prix = 12.5
print(f"prix : {prix}")

quantite = 3
print(f"quantite : {quantite}")

total = prix * quantite
print(f"total : {total}")

itemRemise = prix /10
remise = itemRemise * quantite
print(f"remise : {remise}")

print(f"A payer : {total - remise}")