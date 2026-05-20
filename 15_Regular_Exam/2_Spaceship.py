import math
width_spaceship = float(input())
length_spaceship = float(input())
height_spaceship = float(input())
avg_height_astronauts = float(input())

volume_ship = width_spaceship * length_spaceship * height_spaceship
volume_room = (avg_height_astronauts + 0.40) * 4
people = volume_ship / volume_room

if 3 <= people <= 10:
    print(f'The spacecraft holds {math.floor(people)} astronauts.')
elif people < 3:
    print(f'The spacecraft is too small.')
elif people > 10:
    print(f'The spacecraft is too big.')

