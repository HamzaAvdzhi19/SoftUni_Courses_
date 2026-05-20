price_trip = float(input())
number_puzzels = int(input())
number_dolls = int(input())
number_bears = int(input())
number_minions = int(input())
number_trucks = int(input())

puzzels_price = 2.60
dolls_price = 3
bears_price = 4.10
minions_price = 8.20
trucks_price = 2
discount = 0

total_toys = number_puzzels + number_dolls + number_minions + number_trucks + number_bears

total_sum = (puzzels_price * number_puzzels) + (dolls_price * number_dolls) + (bears_price * number_bears) + (minions_price * number_minions) + (trucks_price * number_trucks)

if total_toys > 50:
    discount = total_sum * 0.25
    total_sum -= discount

rent = total_sum * 0.10
total_sum -= rent

if price_trip <= total_sum:
    print(f'Yes! {total_sum - price_trip:.2f} lv left.')
else:
    print(f'Not enough money! {price_trip - total_sum:.2f} lv needed')

