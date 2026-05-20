budget = float(input())
number_video = int(input())
number_processor = int(input())
number_ram = int(input())

price_video = 250
price_processor = (price_video * number_video) * 0.35
price_ram = (price_video * number_video) * 0.10

total_sum = (number_video * price_video) + (number_processor * price_processor) + (number_ram * price_ram)

if number_video > number_processor:
    discount = total_sum * 0.15
    total_sum -= discount

if budget >= total_sum:
    print(f'You have {budget - total_sum:.2f} leva left!')
else:
    print(f'Not enough money! You need {total_sum - budget:.2f} leva more!')





