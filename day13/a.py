import sys
from collections import deque

with open(sys.argv[1]) as f:
    favorite = int(f.read())

target = tuple(map(int, sys.argv[2:])) or (31, 39)


def is_open(x, y):
    if x < 0 or y < 0:
        return False
    return bin(x * x + 3 * x + 2 * x * y + y + y * y + favorite).count("1") % 2 == 0


start = (1, 1)
seen = {start}
queue = deque([(start, 0)])
while queue:
    (x, y), dist = queue.popleft()
    if (x, y) == target:
        print(dist)
        break
    for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
        if is_open(nx, ny) and (nx, ny) not in seen:
            seen.add((nx, ny))
            queue.append(((nx, ny), dist + 1))
