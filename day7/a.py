import re
import sys


def has_abba(s):
    return any(
        s[i] != s[i + 1] and s[i] == s[i + 3] and s[i + 1] == s[i + 2]
        for i in range(len(s) - 3)
    )


with open(sys.argv[1]) as f:
    lines = [line.strip() for line in f if line.strip()]

count = 0
for line in lines:
    parts = re.split(r"[\[\]]", line)
    outside, inside = parts[0::2], parts[1::2]
    if any(has_abba(s) for s in outside) and not any(has_abba(s) for s in inside):
        count += 1
print(count)
