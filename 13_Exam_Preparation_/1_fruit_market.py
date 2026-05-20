price_strawberry = float(input())
kg_bananas = float(input())
kg_oranges = float(input())
kg_raspberry = float(input())
kg_strawberry = float(input())

raspberry_price = price_strawberry / 2
oranges_price = raspberry_price - (0.4 * raspberry_price)
bananas_price = raspberry_price - (0.8 * raspberry_price)

total_sum = (price_strawberry * kg_strawberry) + (bananas_price * kg_bananas) + (oranges_price * kg_oranges) + (raspberry_price * kg_raspberry)

print(f'{total_sum:.2f}')