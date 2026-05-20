num = int(input())
p1 = p2 = p3 = p4 = p5 = 0

for _ in range(num):
    new_number = int(input())
    if new_number < 200:
        p1 += 1
    elif 200 <= new_number <= 399:
        p2 += 1
    elif 400 <= new_number <= 599:
        p3 += 1
    elif 600 <= new_number <= 799:
        p4 += 1
    elif new_number >= 800:
        p5 += 1


print(f'{(p1 / num * 100):.2f}%')
print(f'{(p2 / num * 100):.2f}%')
print(f'{(p3 / num * 100):.2f}%')
print(f'{(p4 / num * 100):.2f}%')
print(f'{(p5 / num * 100):.2f}%')
