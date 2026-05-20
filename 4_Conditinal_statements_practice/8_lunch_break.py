import math
number = 10.5
result = math.ceil(number)
series_name = input()
episode_time = int(input())
break_time = int(input())

lunch_time = break_time / 8
hanging = break_time / 4
left_time = break_time - lunch_time - hanging
need_time = episode_time - left_time

if left_time >= episode_time:
    print(f'You have enough time to watch {series_name} and left with {(math.ceil(left_time - episode_time))} minutes free time.')
if episode_time > left_time:
    print(f"You don't have enough time to watch {series_name}, you need {(math.ceil(need_time))} more minutes.")