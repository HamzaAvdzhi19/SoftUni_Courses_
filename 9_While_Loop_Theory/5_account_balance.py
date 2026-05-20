sum = input()
total_sum = 0

while sum != 'NoMoreMoney':
    amount = float(sum)
    if amount < 0:
        print(f'Invalid operation!')
        break
    print(f'Increase: {amount:.2f}')
    total_sum += amount
    sum = input()

print(f'Total: {total_sum:.2f}')



