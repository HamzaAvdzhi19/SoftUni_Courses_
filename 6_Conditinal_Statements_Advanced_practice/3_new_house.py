type_flowers = input()
number_flowers = int(input())
budjet = int(input())
total_sum = 0

price_rose = 5.00
price_dahlia = 3.80
price_tulip = 2.80
price_narcissus = 3.00
price_gladiolus = 2.50

if type_flowers == 'Roses':
    total_sum = number_flowers * price_rose
    if number_flowers > 80:
        total_sum -= (total_sum * 0.10)
elif type_flowers == 'Dahlias':
    total_sum = number_flowers * price_dahlia
    if number_flowers > 90:
        total_sum -= (total_sum * 0.15)
elif type_flowers == 'Tulips':
    total_sum = number_flowers * price_tulip
    if number_flowers > 80:
        total_sum -= (total_sum * 0.15)
elif type_flowers == 'Narcissus':
    total_sum = number_flowers * price_narcissus
    if number_flowers < 120:
        total_sum += (total_sum * 0.15)
elif type_flowers == 'Gladiolus':
    total_sum = number_flowers * price_gladiolus
    if number_flowers < 80:
        total_sum += (total_sum * 0.20)

if budjet >= total_sum:
    print(f'Hey, you have a great garden with {number_flowers} {type_flowers} and {budjet - total_sum:.2f} leva left.')
else:
    print(f'Not enough money, you need {total_sum - budjet:.2f} leva more.')
