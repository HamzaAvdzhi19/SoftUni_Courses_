nylon = int(input())
paint = int(input())
thinner = int(input())
hours = int(input())

sum_nylon = (nylon + 2) * 1.50
sum_paint = (paint + (paint * 0.10)) * 14.50
sum_thinner = thinner * 5.00
bags = 0.40

total_sum_amount = sum_nylon + sum_paint + sum_thinner + bags

workers = (total_sum_amount * 0.30) * hours

total_amount = total_sum_amount + workers

print(total_amount)

