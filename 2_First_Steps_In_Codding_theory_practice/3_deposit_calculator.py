deposit = float(input())
period = int(input())
percent = float(input())

interest = deposit * percent/100

month_interest = interest/12

total_amount = deposit + period * month_interest

print(total_amount)