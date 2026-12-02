import sys
from collections import Counter

with open(sys.argv[1]) as f:
    rooms = [line.strip() for line in f if line.strip()]

for room in rooms:
    name, rest = room.rsplit("-", 1)
    sector, checksum = rest.rstrip("]").split("[")
    counts = Counter(c for c in name if c != "-")
    top = "".join(sorted(counts, key=lambda c: (-counts[c], c))[:5])
    if top != checksum:
        continue
    shift = int(sector) % 26
    decrypted = "".join(
        " " if c == "-" else chr((ord(c) - 97 + shift) % 26 + 97) for c in name
    )
    if decrypted == "northpole object storage":
        print(sector)
