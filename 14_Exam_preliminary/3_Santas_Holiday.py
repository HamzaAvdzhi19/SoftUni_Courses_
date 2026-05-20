days_stay = int(input())
type_room = input()
rating = input()
stay_prise = 0
num_nights = days_stay - 1

if type_room == 'room for one person':
    stay_prise += num_nights * 18
elif type_room == 'apartment':
    stay_prise += num_nights * 25
    if num_nights < 10:
        stay_prise -= stay_prise * 30
    elif 10 <= num_nights <= 15:
        stay_prise -= stay_prise * 0.35
    else:
        stay_prise -= stay_prise * 0.50
elif type_room == 'president apartment':
    stay_prise += num_nights * 35
    if num_nights < 10:
        stay_prise -= stay_prise * 10
    elif 10 <= num_nights <= 15:
        stay_prise -= stay_prise * 0.15
    else:
        stay_prise -= stay_prise * 0.20

if rating == 'positive':
    stay_prise += stay_prise * 0.25
elif rating == 'negative':
    stay_prise -= stay_prise * 0.10
print(f'{stay_prise:.2f}')