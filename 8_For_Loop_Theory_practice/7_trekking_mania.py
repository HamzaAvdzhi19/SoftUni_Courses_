groups_number = int(input())
total_people = 0
Musalla = 0
Monblan = 0
Kil = 0
K2 = 0
everest = 0
for idx in range(groups_number):
    group = int(input())
    total_people += group
    if group <= 5:
        Musalla += group
    elif 6 <= group <= 12:
        Monblan += group
    elif 13 <= group <= 25:
        Kil += group
    elif 26 <= group <= 40:
        K2 += group
    elif group >= 41:
        everest += group

print(f'{Musalla / total_people * 100:.2f}%')
print(f'{Monblan / total_people * 100:.2f}%')
print(f'{Kil / total_people * 100:.2f}%')
print(f'{K2 / total_people * 100:.2f}%')
print(f'{everest / total_people * 100:.2f}%')

