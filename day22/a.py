import re
import sys

nodes = []
with open(sys.argv[1]) as f:
    for line in f:
        m = re.match(
            r"/dev/grid/node-x(\d+)-y(\d+)\s+(\d+)T\s+(\d+)T\s+(\d+)T", line
        )
        if m:
            nodes.append(tuple(map(int, m.groups())))

count = 0
for i, (_, _, _, used, _) in enumerate(nodes):
    if used == 0:
        continue
    for j, (_, _, _, _, avail) in enumerate(nodes):
        if i != j and avail >= used:
            count += 1
print(count)
