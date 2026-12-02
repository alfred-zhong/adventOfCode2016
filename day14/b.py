import hashlib
import re
import sys

with open(sys.argv[1]) as f:
    salt = f.read().strip()

stretch = int(sys.argv[2]) if len(sys.argv) > 2 else 2016
cache = {}


def digest(i):
    if i not in cache:
        h = hashlib.md5(f"{salt}{i}".encode()).hexdigest()
        for _ in range(stretch):
            h = hashlib.md5(h.encode()).hexdigest()
        cache[i] = h
    return cache[i]


keys = []
i = 0
while len(keys) < 64:
    h = digest(i)
    m = re.search(r"(.)\1\1", h)
    if m and any(m.group(1) * 5 in digest(j) for j in range(i + 1, i + 1001)):
        keys.append(i)
    i += 1
print(keys[-1])
