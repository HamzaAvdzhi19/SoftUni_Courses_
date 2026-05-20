days = int(input())
total_food = float(input())

biscuits = 0.0
total_eaten = 0
dog_total = 0
cat_total = 0

for day in range(1, days + 1):
    dog = int(input())
    cat = int(input())

    dog_total += dog
    cat_total += cat
    eaten_today = dog + cat
    total_eaten += eaten_today

    if day % 3 == 0:
        biscuits += eaten_today * 0.10

print(f"Total eaten biscuits: {round(biscuits)}gr.")
print(f"{(total_eaten / total_food) * 100:.2f}% of the food has been eaten.")
print(f"{(dog_total / total_eaten) * 100:.2f}% eaten from the dog.")
print(f"{(cat_total / total_eaten) * 100:.2f}% eaten from the cat.")