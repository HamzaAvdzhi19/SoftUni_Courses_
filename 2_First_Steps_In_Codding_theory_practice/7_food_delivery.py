chicken_menus = int(input())
fish_menus = int(input())
vegeterian_menus = int(input())

chicken_menu_cost = 10.35
fish_menu_cost = 12.40
vegeterian_menu_cost = 8.15

chicken_cost = chicken_menus * chicken_menu_cost
fish_cost = fish_menus * fish_menu_cost
vegeterian_cost = vegeterian_menus * vegeterian_menu_cost

total_cost_menus = chicken_cost + fish_cost + vegeterian_cost

disert = total_cost_menus * 0.20
delivery = 2.50

total_amount = total_cost_menus + disert + delivery

print(total_amount)
