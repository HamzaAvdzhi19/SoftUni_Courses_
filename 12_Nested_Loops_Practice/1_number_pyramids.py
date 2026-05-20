n = int(input()) # 7
counter = 1
for row in range(1, n + 1): # 1 ,
    for col in range(1, row + 1): # 1 ,2 , 3, 4
        if counter > n:
            break
        print(counter, end=' ')
        counter += 1
    print()


