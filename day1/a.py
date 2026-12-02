import sys

with open(sys.argv[1]) as f:
    moves = [m.strip() for m in f.read().split(",")]

steps = [(0, 1), (1, 0), (0, -1), (-1, 0)]
x = y = 0
d = 0
for m in moves:
    d = (d + (1 if m[0] == "R" else -1)) % 4
    n = int(m[1:])
    x += steps[d][0] * n
    y += steps[d][1] * n
print(abs(x) + abs(y))
