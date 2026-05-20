sum_prime_number = 0
sum_none_prime_number = 0

while True:
    none_prime_number = False
    new_input = input()

    if new_input == 'stop':
        break

    new_number = int(new_input)

    if new_number < 0:
        print(f'Number is negative.')
        continue
    else:
        for number in range(2, int(new_number ** 0.5) + 1):
            if new_number % 2 == 0:
                sum_none_prime_number += new_number
                none_prime_number = True
                break

    if not none_prime_number:
        sum_prime_number += new_number

print(f'Sum of all prime numbers is: {sum_prime_number}')
print(f'Sum of all non prime numbers is: {sum_none_prime_number}')



