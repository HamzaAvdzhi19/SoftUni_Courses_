budget = float(input())
destination = input()
season = input()
days = int(input())
day_price = 0

if season == 'Winter':
    if destination == 'Dubai':
        day_price = 45000
    elif destination == 'Sofia':
        day_price = 17000
    elif destination == 'London':
        day_price = 24000
if season == 'Summer':
    if destination == 'Dubai':
        day_price = 40000
    elif destination == 'Sofia':
        day_price = 12500
    elif destination == 'London':
        day_price = 20250

sum = days * day_price
if destination == 'Sofia':
    sum += (sum * 0.25)
elif destination == 'Dubai':
    sum -= (sum * 0.30)

if budget > sum:
    print(f'The budget for the movie is enough! We have {budget - sum:.2f} leva left!')
else:
    print(f'The director needs {sum - budget:.2f} leva more!')

