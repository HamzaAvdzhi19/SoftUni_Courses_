number = float(input())
gender = input()

if gender == 'm':
    if number < 16:
        print('Master')
    else:
        print('Mr.')
else:
    if number < 16:
        print('Miss')
    else:
        print('Ms.')


