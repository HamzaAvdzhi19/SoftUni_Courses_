actor_name = input()
point = float(input())
evaluators = int(input())

for idx in range(evaluators):
    evaluator_name = input()
    evaluator_points = float(input())
    total_points = ((len(evaluator_name) * evaluator_points) / 2)

    point += total_points

    if point > 1250.5:
        print(f'Congratulations, {actor_name} got a nominee for leading role with {point:.1f}!')
        break

else:
    print(f'Sorry, {actor_name} you need {1250.5 - point:.1f} more!')
