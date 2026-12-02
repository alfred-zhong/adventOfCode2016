import re
import sys
from collections import deque
from itertools import combinations

pairs = {}
with open(sys.argv[1]) as f:
    for floor, line in enumerate(f):
        for m in re.finditer(r"(\w+) generator", line):
            pairs.setdefault(m.group(1), [None, None])[0] = floor
        for m in re.finditer(r"(\w+)-compatible microchip", line):
            pairs.setdefault(m.group(1), [None, None])[1] = floor


def valid(config):
    for floor in range(4):
        gens = {i for i, (g, c) in enumerate(config) if g == floor}
        chips = {i for i, (g, c) in enumerate(config) if c == floor}
        if gens and any(i not in gens for i in chips):
            return False
    return True


def canon(elevator, config):
    return elevator, tuple(sorted(config))


for name in ("elerium", "dilithium"):
    pairs[name] = [0, 0]

start = canon(0, [tuple(p) for p in pairs.values()])
seen = {start}
queue = deque([(start, 0)])
while queue:
    (elevator, config), dist = queue.popleft()
    if all(g == 3 and c == 3 for g, c in config):
        print(dist)
        break
    items = [(i, 0) for i, (g, c) in enumerate(config) if g == elevator]
    items += [(i, 1) for i, (g, c) in enumerate(config) if c == elevator]
    for size in (1, 2):
        for chosen in combinations(items, size):
            for target in (elevator - 1, elevator + 1):
                if not 0 <= target < 4:
                    continue
                new = [list(p) for p in config]
                for i, kind in chosen:
                    new[i][kind] = target
                new = [tuple(p) for p in new]
                if not valid(new):
                    continue
                state = canon(target, new)
                if state in seen:
                    continue
                seen.add(state)
                queue.append((state, dist + 1))
