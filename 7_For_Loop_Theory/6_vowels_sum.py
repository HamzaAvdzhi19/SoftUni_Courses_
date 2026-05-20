text = input()
vowels = 0
for _ in text:
    if _ == 'a':
        vowels += 1
    elif _ == 'e':
        vowels += 2
    elif _ == 'i':
        vowels += 3
    elif _ == 'o':
        vowels += 4
    elif _ == 'u':
        vowels += 5

print(vowels)