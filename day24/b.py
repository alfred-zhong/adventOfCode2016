import sys
from collections import deque
from itertools import permutations

with open(sys.argv[1]) as f:
    grid = [line.rstrip("\n") for line in f if line.strip()]

points = {}
for y, row in enumerate(grid):
    for x, ch in enumerate(row):
        if ch.isdigit():
            points[ch] = (x, y)


def distances(src):
    dist = {src: 0}
    queue = deque([src])
    while queue:
        x, y = queue.popleft()
        for target in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            nx, ny = target
            if (
                0 <= ny < len(grid) and 0 <= nx < len(grid[ny])
                and grid[ny][nx] != "#" and target not in dist
            ):
                dist[target] = dist[(x, y)] + 1
                queue.append(target)
    return dist


dist = {point: distances(pos) for point, pos in points.items()}

best = None
others = [p for p in points if p != "0"]
for order in permutations(others):
    total = 0
    current = "0"
    for nxt in order:
        total += dist[current][points[nxt]]
        current = nxt
    total += dist[current][points["0"]]
    best = total if best is None else min(best, total)
print(best)
