import sys

number = int(input())
total_sum = 0
max_number = -sys.maxsize
for _ in range(number):
    new_number = int(input())
    total_sum += new_number
    if new_number > max_number:
        max_number = new_number


if max_number == (total_sum - max_number):
    print(f'Yes')
    print(f'Sum = {max_number}')
else:
    diff = (max_number - (total_sum - max_number))
    print(f'No')
    print(f'Diff = {abs(diff)}')

