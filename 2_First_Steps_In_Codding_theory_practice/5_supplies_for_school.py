pencils_ = int(input())
markers_ = int(input())
cleaner_ = int(input())
discount_prct = int(input())

pencils = 5.80
markers = 7.20
cleaner = 1.2

packet_pencils = pencils_ * pencils
packet_markers = markers_ * markers
packet_cleaner = cleaner_ * cleaner

total_amount = pencils_ * pencils + markers_ * markers + cleaner_ * cleaner

total_with_discount = total_amount - (total_amount * discount_prct /100)

print(total_with_discount)
