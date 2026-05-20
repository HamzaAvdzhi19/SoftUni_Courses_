price_dollars_processor = float(input())
price_dollars_videocard = float(input())
price_dollars_ram = float(input())
number_ram = int(input())
discount = float(input())

lev_processor = price_dollars_processor * 1.57
lev_videocard = price_dollars_videocard * 1.57
lev_ram = price_dollars_ram * 1.57
total_ram = lev_ram * number_ram

lev_processor -= (lev_processor * discount)
lev_videocard -= (lev_videocard * discount)

total_lev = lev_processor + lev_videocard + total_ram
print(f'Money needed - {total_lev:.2f} leva.')