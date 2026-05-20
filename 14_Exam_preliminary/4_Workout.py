import math

N = int(input())
M = float(input())

total = M
current = M

for _ in range(N):
    percent = int(input())
    current *= (1 + percent / 100)
    total += current

diff = total - 1000

if total >= 1000:
    print(f"You've done a great job running {math.ceil(diff)} more kilometers!")
else:
    print(f"Sorry Mrs. Ivanova, you need to run {math.ceil(-diff)} more kilometers")