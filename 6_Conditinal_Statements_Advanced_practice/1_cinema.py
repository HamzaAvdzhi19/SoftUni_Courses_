projection = input()
rows = int(input())
columns = int(input())
price = 0
income = 0

if projection == 'Premiere':
    price = 12.00
    income = rows * columns * price
elif projection == 'Normal':
    price = 7.50
    income = rows * columns * price
elif projection == 'Discount':
    price = 5.00
    income = rows * columns * price

print(f'{income:.2f} leva')