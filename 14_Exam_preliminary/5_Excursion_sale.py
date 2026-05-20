ex_sea = int(input())
ex_mountain = int(input())
profit = 0
sea_price = 680
maountain_price = 499
while True:
    name_ex = input()
    if ex_sea == 0 and ex_mountain == 0:
        print(f'Good job! Everything is sold.')
        break
    if name_ex == 'Stop':
        break
    if name_ex == 'sea':
        if ex_sea > 0:
            profit += sea_price
            ex_sea -= 1
    elif name_ex == 'mountain':
        if ex_mountain > 0:
            profit += maountain_price
            ex_mountain -= 1

print(f'Profit: {profit} leva.')