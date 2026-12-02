import sys

ranges = []
with open(sys.argv[1]) as f:
    for line in f:
        line = line.strip()
        if line:
            ranges.append(tuple(map(int, line.split("-"))))
ranges.sort()

cur = 0
for low, high in ranges:
    if low > cur:
        break
    cur = max(cur, high + 1)
print(cur)
