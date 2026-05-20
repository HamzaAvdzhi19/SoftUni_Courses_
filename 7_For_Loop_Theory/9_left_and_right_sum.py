n = int(input())
left_side = 0
right_side = 0

for _ in range(2 * n):
    new_numbers = int(input())

    if _ < n:
        left_side += new_numbers
    else:
        right_side += new_numbers

if left_side == right_side:
    print(f'Yes, sum = {left_side}')
else:
    print(f'No, diff = {abs(left_side - right_side)}')