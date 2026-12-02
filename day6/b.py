import sys
from collections import Counter

with open(sys.argv[1]) as f:
    lines = [line.strip() for line in f if line.strip()]

print("".join(Counter(col).most_common()[-1][0] for col in zip(*lines)))
