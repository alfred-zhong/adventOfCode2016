import sys

ranges = []
with open(sys.argv[1]) as f:
    for line in f:
        line = line.strip()
        if line:
            ranges.append(tuple(map(int, line.split("-"))))
ranges.sort()

max_ip = int(sys.argv[2]) if len(sys.argv) > 2 else 4294967295
cur = 0
allowed = 0
for low, high in ranges:
    if high < cur:
        continue
    if low > cur:
        allowed += low - cur
    cur = max(cur, high + 1)
if cur <= max_ip:
    allowed += max_ip - cur + 1
print(allowed)
