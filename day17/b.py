import hashlib
import sys

with open(sys.argv[1]) as f:
    code = f.read().strip()

MOVES = [("U", 0, -1), ("D", 0, 1), ("L", -1, 0), ("R", 1, 0)]


def open_doors(path):
    h = hashlib.md5(f"{code}{path}".encode()).hexdigest()
    return [h[i] in "bcdef" for i in range(4)]


best = 0
stack = [(0, 0, "")]
while stack:
    x, y, path = stack.pop()
    if (x, y) == (3, 3):
        best = max(best, len(path))
        continue
    for (letter, dx, dy), opened in zip(MOVES, open_doors(path)):
        nx, ny = x + dx, y + dy
        if opened and 0 <= nx < 4 and 0 <= ny < 4:
            stack.append((nx, ny, path + letter))
print(best)
