goal = 10000
step_walked = 0

while True:
    new_input = input()

    if new_input == 'Going home':
        step_to_home = int(input())
        step_walked += step_to_home
        if step_walked < goal:
            print(f'{goal - step_walked} more steps to reach goal.')
        else:
            print('Goal reached! Good job!')
            print(f'{step_walked - goal} steps over the goal!')
        break

    step_walked += int(new_input)

    if step_walked >= goal:
        print('Goal reached! Good job!')
        print(f'{step_walked - goal} steps over the goal!')
        break

