import re
import sys

W = int(sys.argv[2]) if len(sys.argv) > 2 else 50
H = int(sys.argv[3]) if len(sys.argv) > 3 else 6

grid = [[0] * W for _ in range(H)]
with open(sys.argv[1]) as f:
    for line in f:
        line = line.strip()
        if line.startswith("rect"):
            a, b = map(int, re.match(r"rect (\d+)x(\d+)", line).groups())
            for y in range(b):
                for x in range(a):
                    grid[y][x] = 1
        elif "row" in line:
            y, b = map(int, re.search(r"y=(\d+) by (\d+)", line).groups())
            grid[y] = grid[y][-b:] + grid[y][:-b]
        else:
            x, b = map(int, re.search(r"x=(\d+) by (\d+)", line).groups())
            col = [grid[y][x] for y in range(H)]
            col = col[-b:] + col[:-b]
            for y in range(H):
                grid[y][x] = col[y]
for row in grid:
    print("".join("#" if p else "." for p in row))
