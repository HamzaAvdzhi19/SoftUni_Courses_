number = int(input())

for n in range(number + 1):
    if n % 2 == 0:
        result = 2 ** n
        print(result)