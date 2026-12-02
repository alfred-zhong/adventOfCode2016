import sys
from collections import Counter

total = 0
with open(sys.argv[1]) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        name, rest = line.rsplit("-", 1)
        sector, checksum = rest.rstrip("]").split("[")
        counts = Counter(c for c in name if c != "-")
        top = "".join(sorted(counts, key=lambda c: (-counts[c], c))[:5])
        if top == checksum:
            total += int(sector)
print(total)
