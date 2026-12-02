import re
import sys


def aba_pairs(s):
    return {
        (s[i], s[i + 1])
        for i in range(len(s) - 2)
        if s[i] == s[i + 2] and s[i] != s[i + 1]
    }


with open(sys.argv[1]) as f:
    lines = [line.strip() for line in f if line.strip()]

count = 0
for line in lines:
    parts = re.split(r"[\[\]]", line)
    outside, inside = parts[0::2], parts[1::2]
    out_pairs = set().union(*(aba_pairs(s) for s in outside))
    in_pairs = set().union(*({(b, a) for a, b in aba_pairs(s)} for s in inside))
    if out_pairs & in_pairs:
        count += 1
print(count)
