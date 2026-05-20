grass_land = float(input())
kvm_grass = 7.61

grass_money = kvm_grass * grass_land
discount = grass_money * 0.18
total_sum = grass_money - discount

print(f'The final price is: {total_sum} lv.')
print(f'The discount is: {discount} lv.')
