tax = int(input())

sneakers = tax - (tax * 0.40)
equip = sneakers - (sneakers * 0.20)
ball = equip * 0.25
accessoaries = ball * 0.20

total_amount = sneakers + equip + accessoaries + ball + tax

print(total_amount)
