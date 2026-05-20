budget = int(input())
season = input()
fishers_number = int(input())
total_rent = 0

if season == 'Spring':
    total_rent = 3000
    if 1 < fishers_number <= 6:
        total_rent -= total_rent * 0.10
    elif 7 < fishers_number <= 11:
        total_rent -= total_rent * 0.15
    elif fishers_number > 11:
        total_rent -= total_rent * 0.25
elif season == 'Summer' or season == 'Autumn':
    total_rent = 4200
    if 1 < fishers_number <= 6:
        total_rent -= total_rent * 0.10
    elif 7 < fishers_number <= 11:
        total_rent -= total_rent * 0.15
    elif fishers_number > 11:
        total_rent -= total_rent * 0.25
elif season == 'Winter':
    total_rent = 2600
    if 1 < fishers_number <= 6:
        total_rent -= total_rent * 0.10
    elif 7 < fishers_number <= 11:
        total_rent -= total_rent * 0.15
    elif fishers_number > 12:
        total_rent -= total_rent * 0
if (fishers_number % 2 == 0) and (season != 'Autumn'):
    total_rent -= total_rent * 0.05
if budget >= total_rent:
    print(f'Yes! You have {budget - total_rent:.2f} leva left.')
else:
    print(f'Not enough money! You need {total_rent - budget:.2f} leva.')