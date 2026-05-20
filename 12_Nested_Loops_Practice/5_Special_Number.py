N = int(input())
is_found = False
for _ in range(1111, 9999 + 1):
    number_to_str = str(_)
    for digit in number_to_str:
        if int(digit) == 0:
            is_found = False
            break
        elif N % int(digit) == 0:
            is_found = True
        else:
            is_found = False
            break
    if is_found:
        print(_ , end=' ')
