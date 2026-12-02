import sys

with open(sys.argv[1]) as f:
    row = f.read().strip()

rows = int(sys.argv[2]) if len(sys.argv) > 2 else 400000

width = len(row)
mask = (1 << width) - 1
bits = 0
for i, c in enumerate(row):
    if c == "^":
        bits |= 1 << i

safe = 0
for _ in range(rows):
    safe += width - bits.bit_count()
    bits = ((bits >> 1) ^ (bits << 1)) & mask
print(safe)
