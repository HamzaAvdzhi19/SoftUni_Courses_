locations = int(input())
avg_ = 0
for idx in range(locations):
    days = int(input())
    hope_produce = float(input())
    for _ in range(days):
        gold = float(input())
        avg_ += gold

    avg_produce = avg_ / days
    if avg_produce >= hope_produce:
        print(f'Good job! Average gold per day: {avg_produce:.2f}.')
    elif hope_produce > avg_produce:
        print(f'You need {hope_produce - avg_produce:.2f} gold.')
