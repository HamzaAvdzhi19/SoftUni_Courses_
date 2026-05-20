pages = int(input())
pages_hour = int(input())
days = int(input())

total_time = pages / pages_hour

hours_per_day = total_time//days

print(hours_per_day)