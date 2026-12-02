import re
import sys
from math import gcd

discs = []
with open(sys.argv[1]) as f:
    for line in f:
        m = re.search(
            r"#(\d+) has (\d+) positions; at time=0, it is at position (\d+)", line
        )
        if m:
            discs.append(tuple(map(int, m.groups())))

t = 0
step = 1
for disc, size, pos in discs:
    want = (-pos - disc) % size
    while t % size != want:
        t += step
    step = step * size // gcd(step, size)
print(t)
