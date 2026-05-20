open_tabs = int(input())
salary = int(input())
flag = True
for _ in range(open_tabs):
    new_tab = input()
    if new_tab == 'Facebook':
        salary -= 150
    elif new_tab == 'Instagram':
        salary -= 100
    elif new_tab == 'Reddit':
        salary -= 50
    if salary <= 0:
        print(f'You have lost your salary.')
        flag = False
        break
if flag:
    print(f'{salary}')