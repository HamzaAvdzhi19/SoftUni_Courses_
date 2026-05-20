n = int(input())
number_of_presentation = 0
total_score = 0
while True:
    present_name = input()
    if present_name == 'Finish':
        break

    number_of_presentation += 1
    score_present = 0.0

    for _ in range(n):
        score = float(input())
        score_present += score

    avg_score_per_presentation = score_present / n
    total_score += avg_score_per_presentation

    print(f'{present_name} - {(avg_score_per_presentation):.2f}.')

print(f"Student's final assessment is {(total_score / number_of_presentation):.2f}.")