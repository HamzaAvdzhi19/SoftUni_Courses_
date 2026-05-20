days_spend = int(input())
type_place = input()
rate = input()
nights_days = days_spend - 1
total_sum = 0

room_for_one_person_price = 18.00
apartment_price = 25.00
president_apartment_price = 35.00

if type_place == 'room for one person':
    total_sum = nights_days * room_for_one_person_price
elif type_place == 'apartment':
    total_sum = nights_days * apartment_price
    if days_spend < 10:
        total_sum -= total_sum * 0.30
    elif 10 <= days_spend <= 15:
        total_sum -= total_sum * 0.35
    elif days_spend > 15:
        total_sum -= total_sum * 0.50
elif type_place == 'president apartment':
    total_sum = nights_days * president_apartment_price
    if days_spend < 10:
        total_sum -= total_sum * 0.10
    elif 10 <= days_spend <= 15:
        total_sum -= total_sum * 0.15
    elif days_spend > 15:
        total_sum -= total_sum * 0.20
if rate == 'positive':
    total_sum += total_sum * 0.25
elif rate == 'negative':
    total_sum -= total_sum * 0.10

print(f'{total_sum:.2f}')









