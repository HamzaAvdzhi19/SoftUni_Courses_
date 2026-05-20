budget = float(input())
num_nights = int(input())
price_per_night = float(input())
percent_up_costs = int(input())
total_sum = 0

if num_nights > 7:
    price_per_night -= (0.05 * price_per_night)

total_sum += num_nights * price_per_night
pr_cost = budget * (percent_up_costs / 100)
total_sum += pr_cost

if budget >= total_sum:
    print(f'Ivanovi will be left with {budget - total_sum:.2f} leva after vacation.')
else:
    print(f'{total_sum - budget:.2f} leva needed.')

