budjet = float(input())
season = input()
destination = ''
spend_money = 0
kind_rest = ''
if budjet <= 100:
    destination = 'Bulgaria'
    if season == 'summer':
        spend_money = budjet * 0.30
        kind_rest = 'Camp'

    elif season == 'winter':
        spend_money = budjet * 0.70
        kind_rest = 'Hotel'

elif 100 < budjet <= 1000:
    destination = 'Balkans'
    if season == 'summer':
        spend_money = budjet * 0.40
        kind_rest = 'Camp'

    elif season == 'winter':
        spend_money = budjet * 0.80
        kind_rest = 'Hotel'
elif budjet > 1000:
    destination = 'Europe'
    spend_money = budjet * 0.90
    kind_rest = 'Hotel'

print(f'Somewhere in {destination}')
print(f'{kind_rest} - {spend_money:.2f}')