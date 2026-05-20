number_points = int(input())
bonus = 0
if number_points <= 100:
    bonus = 5
elif 100 < number_points <= 1000:
    bonus = number_points * 0.20
else:
    bonus = (number_points * 0.10)

if number_points % 2 == 0:
    bonus += 1

if number_points % 10 == 5:
    bonus += 2

print(bonus)
print(number_points + bonus)

