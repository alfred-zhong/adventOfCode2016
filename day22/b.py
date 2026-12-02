import re
import sys
from collections import deque

nodes = {}
with open(sys.argv[1]) as f:
    for line in f:
        m = re.match(
            r"/dev/grid/node-x(\d+)-y(\d+)\s+(\d+)T\s+(\d+)T\s+(\d+)T", line
        )
        if m:
            x, y, size, used, avail = map(int, m.groups())
            nodes[(x, y)] = (size, used, avail)

empty = next(p for p, v in nodes.items() if v[1] == 0)
goal = (max(x for x, y in nodes), 0)
limit = nodes[empty][0]

seen = {(empty, goal)}
queue = deque([(empty, goal, 0)])
while queue:
    e, g, dist = queue.popleft()
    if g == (0, 0):
        print(dist)
        break
    ex, ey = e
    for nt in ((ex + 1, ey), (ex - 1, ey), (ex, ey + 1), (ex, ey - 1)):
        if nt not in nodes or nodes[nt][1] > limit:
            continue
        state = (nt, e if nt == g else g)
        if state in seen:
            continue
        seen.add(state)
        queue.append((state[0], state[1], dist + 1))
