import sys

numbers = int(input())
max_number = -sys.maxsize
min_number = sys.maxsize

for _ in range(numbers):
    new_numbers = int(input())

    if new_numbers > max_number:
        max_number = new_numbers

    if new_numbers < min_number:
        min_number = new_numbers

print(f'Max number: {max_number}')
print(f'Min number: {min_number}')

