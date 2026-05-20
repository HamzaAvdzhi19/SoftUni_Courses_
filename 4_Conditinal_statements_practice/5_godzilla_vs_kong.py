budget = float(input())
spectators = int(input())
spectators_clothes = float(input())
decor = budget * 0.10


if spectators > 150:
    discount = spectators_clothes * 0.10
    spectators_clothes -= discount

total_sum = decor + (spectators_clothes * spectators)

if budget >= total_sum:
    print('Action!')
    print(f'Wingard starts filming with {(budget - total_sum):.2f} leva left.')

else:
    print('Not enough money!')
    print(f'Wingard needs {(total_sum - budget):.2f} leva more.')