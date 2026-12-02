import sys

ROWS = [
    "  1  ",
    " 234 ",
    "56789",
    " ABC ",
    "  D  ",
]
DELTA = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}

with open(sys.argv[1]) as f:
    lines = f.read().split()

r, c = 2, 0
code = ""
for line in lines:
    for m in line:
        dr, dc = DELTA[m]
        nr, nc = r + dr, c + dc
        if 0 <= nr < 5 and 0 <= nc < 5 and ROWS[nr][nc] != " ":
            r, c = nr, nc
    code += ROWS[r][c]
print(code)
