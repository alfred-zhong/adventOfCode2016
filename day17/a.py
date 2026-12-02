import hashlib
import sys
from collections import deque

with open(sys.argv[1]) as f:
    code = f.read().strip()

MOVES = [("U", 0, -1), ("D", 0, 1), ("L", -1, 0), ("R", 1, 0)]


def open_doors(path):
    h = hashlib.md5(f"{code}{path}".encode()).hexdigest()
    return [h[i] in "bcdef" for i in range(4)]


queue = deque([(0, 0, "")])
while queue:
    x, y, path = queue.popleft()
    if (x, y) == (3, 3):
        print(path)
        break
    for (letter, dx, dy), opened in zip(MOVES, open_doors(path)):
        nx, ny = x + dx, y + dy
        if opened and 0 <= nx < 4 and 0 <= ny < 4:
            queue.append((nx, ny, path + letter))
