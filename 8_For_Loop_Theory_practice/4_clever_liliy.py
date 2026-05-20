age = int(input())
washing_machine = float(input())
price_per_toy = int(input())
savings = 0
coefficient = 1
for _ in range(1, age + 1):
    if _ % 2 != 0:
        savings += price_per_toy
    elif _ % 2 == 0:
        savings += (coefficient * 10)
        savings -= 1
        coefficient += 1

if savings >= washing_machine:
    print(f'Yes! {(savings - washing_machine):.2f}')
else:
    print(f'No! {(washing_machine - savings):.2f}')

