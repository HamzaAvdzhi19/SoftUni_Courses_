team = input()
type_souvenir = input()
buy_souvenirs = int(input())

total_sum = 0
valid_country = True
valid_stock = True

if team == 'Argentina':
    if type_souvenir == 'flags':
        total_sum = 3.25
    elif type_souvenir == 'caps':
        total_sum = 7.20
    elif type_souvenir == 'posters':
        total_sum = 5.10
    elif type_souvenir == 'stickers':
        total_sum = 1.25
    else:
        valid_stock = False

elif team == 'Brazil':
    if type_souvenir == 'flags':
        total_sum = 4.20
    elif type_souvenir == 'caps':
        total_sum = 8.50
    elif type_souvenir == 'posters':
        total_sum = 5.35
    elif type_souvenir == 'stickers':
        total_sum = 1.20
    else:
        valid_stock = False

elif team == 'Croatia':
    if type_souvenir == 'flags':
        total_sum = 2.75
    elif type_souvenir == 'caps':
        total_sum = 6.90
    elif type_souvenir == 'posters':
        total_sum = 4.95
    elif type_souvenir == 'stickers':
        total_sum = 1.10
    else:
        valid_stock = False

elif team == 'Denmark':
    if type_souvenir == 'flags':
        total_sum = 3.10
    elif type_souvenir == 'caps':
        total_sum = 6.50
    elif type_souvenir == 'posters':
        total_sum = 4.80
    elif type_souvenir == 'stickers':
        total_sum = 0.90
    else:
        valid_stock = False

else:
    valid_country = False

if not valid_country:
    print("Invalid country!")
elif not valid_stock:
    print("Invalid stock!")
else:
    total = total_sum * buy_souvenirs
    print(f"Pepi bought {buy_souvenirs} {type_souvenir} of {team} for {total:.2f} lv.")







