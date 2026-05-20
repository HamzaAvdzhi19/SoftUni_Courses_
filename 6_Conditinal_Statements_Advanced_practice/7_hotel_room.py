month = input()
number_nights = int(input())

price_studio = 0
price_apartment = 0

if month == 'May' or month == 'October':
    price_studio = 50
    price_apartment = 65
    if 7 < number_nights <= 14:
        price_studio *= 0.95
    elif number_nights > 14:
        price_studio *= 0.70

elif month == 'June' or month == 'September':
    price_studio = 75.20
    price_apartment = 68.70
    if number_nights > 14:
        price_studio *= 0.80

elif month == 'July' or month == 'August':
    price_studio = 76
    price_apartment = 77

# отстъпка за апартамент
if number_nights > 14:
    price_apartment *= 0.90

total_price_apartment = number_nights * price_apartment
total_price_studio = number_nights * price_studio

print(f"Apartment: {total_price_apartment:.2f} lv.")
print(f"Studio: {total_price_studio:.2f} lv.")


