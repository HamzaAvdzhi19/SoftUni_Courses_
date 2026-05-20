k = int(input())
l = int(input())
m = int(input())
n = int(input())

valid_changes = 0
stop = False

for i in range(k, 9):  # i from K to 8
    if i > 8:
        break
    for j in range(9, l - 1, -1):  # j from 9 down to L
        for x in range(m, 9):  # x from M to 8
            if x > 8:
                break
            for y in range(9, n - 1, -1):  # y from 9 down to N

                # possible change: first digits even, second digits odd
                if i % 2 == 0 and j % 2 == 1 and x % 2 == 0 and y % 2 == 1:
                    if i == x and j == y:
                        print("Cannot change the same player.")
                    else:
                        print(f"{i}{j} - {x}{y}")
                        valid_changes += 1

                    if valid_changes == 6:
                        stop = True
                        break
            if stop:
                break
        if stop:
            break
    if stop:
        break