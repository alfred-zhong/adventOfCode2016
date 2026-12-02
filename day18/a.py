import sys

with open(sys.argv[1]) as f:
    row = f.read().strip()

rows = int(sys.argv[2]) if len(sys.argv) > 2 else 40

safe = 0
for _ in range(rows):
    safe += row.count(".")
    padded = "." + row + "."
    row = "".join("^" if padded[i] != padded[i + 2] else "." for i in range(len(row)))
print(safe)
