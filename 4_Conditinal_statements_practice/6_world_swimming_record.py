record = float(input())
meters = float(input())
seconds_per_meter = float(input())

time = meters * seconds_per_meter
water_resistent = (meters //15) * 12.5
total_time = time + water_resistent

if record > total_time:
    print(f'Yes, he succeeded! The new world record is {total_time:.2f} seconds.')

else:
    print(f'No, he failed! He was {total_time - record:.2f} seconds slower.')
