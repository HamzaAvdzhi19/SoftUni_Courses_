tshirt_price = float(input())
money_to_reach_ball = float(input())

shorts = tshirt_price * 0.75
socks = shorts * 0.20
boots = (shorts + tshirt_price) * 2

total_sum = tshirt_price + shorts + socks + boots
total_sum -= (total_sum * 0.15)

if total_sum >= money_to_reach_ball:
    print(f'Yes, he will earn the world-cup replica ball!')
    print(f'His sum is {total_sum:.2f} lv.')
else:
    print(f'No, he will not earn the world-cup replica ball.')
    print(f'He needs {money_to_reach_ball - total_sum:.2f} lv. more.')