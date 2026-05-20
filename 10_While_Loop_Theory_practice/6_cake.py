cake_lenght = int(input())
cake_wide = int(input())

total_pieces = cake_lenght * cake_wide

while True:
    new_input = input()
    if new_input == 'STOP':
        print(f'{total_pieces} pieces are left.')
        break

    total_pieces -= int(new_input)

    if total_pieces <= 0:
        print(f'No more cake left! You need {abs(total_pieces)} pieces more.')
        break
