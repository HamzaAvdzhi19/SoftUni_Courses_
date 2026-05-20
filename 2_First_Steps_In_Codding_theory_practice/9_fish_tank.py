lenght = int(input())
width = int(input())
height = int(input())
pct = float(input())

volume = lenght * width * height
volume_l = volume/1000
takse = 1-pct/100
litrs = volume_l * takse

print(litrs)