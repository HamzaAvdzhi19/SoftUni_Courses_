import math
avg_speed = float(input())
gas_per_100km = float(input())

total_road = 2 * 384400
total_hours_road = total_road / avg_speed
total_hours = total_hours_road + 3
fuel = (total_road * gas_per_100km) / 100

print(math.ceil(total_hours))
print(round(fuel))