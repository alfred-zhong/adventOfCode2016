import sys

KEYPAD = ["123", "456", "789"]
DELTA = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}

with open(sys.argv[1]) as f:
    lines = f.read().split()

r = c = 1
code = ""
for line in lines:
    for m in line:
        dr, dc = DELTA[m]
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            r, c = nr, nc
    code += KEYPAD[r][c]
print(code)
