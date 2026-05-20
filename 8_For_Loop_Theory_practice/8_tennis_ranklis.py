from math import floor

tournaments = int(input())
starting_points = int(input())

wins = 0
points_from_tournaments = 0

for _ in range(tournaments):
    levels = input()

    if levels == 'W':
        starting_points += 2000
        points_from_tournaments += 2000
        wins += 1
    elif levels == 'F':
        starting_points += 1200
        points_from_tournaments += 1200
    elif levels == 'SF':
        starting_points += 720
        points_from_tournaments += 720

print(f'Final points: {starting_points}')
print(f'Average points: {floor(points_from_tournaments / tournaments)}')
print(f'{(wins / tournaments * 100):.2f}%')



