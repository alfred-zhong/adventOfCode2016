import sys
from itertools import permutations


def scramble(s, ops):
    for op in ops:
        parts = op.split()
        if parts[0] == "swap" and parts[1] == "position":
            x, y = int(parts[2]), int(parts[5])
            chars = list(s)
            chars[x], chars[y] = chars[y], chars[x]
            s = "".join(chars)
        elif parts[0] == "swap":
            x, y = parts[2], parts[5]
            chars = list(s)
            i, j = chars.index(x), chars.index(y)
            chars[i], chars[j] = chars[j], chars[i]
            s = "".join(chars)
        elif parts[0] == "rotate" and parts[1] in ("left", "right"):
            n = int(parts[2]) % len(s)
            if n:
                s = s[-n:] + s[:-n] if parts[1] == "right" else s[n:] + s[:n]
        elif parts[0] == "rotate":
            i = s.index(parts[-1])
            n = (1 + i + (1 if i >= 4 else 0)) % len(s)
            if n:
                s = s[-n:] + s[:-n]
        elif parts[0] == "reverse":
            x, y = int(parts[2]), int(parts[4])
            s = s[:x] + s[x:y + 1][::-1] + s[y + 1:]
        elif parts[0] == "move":
            x, y = int(parts[2]), int(parts[5])
            chars = list(s)
            chars.insert(y, chars.pop(x))
            s = "".join(chars)
    return s


with open(sys.argv[1]) as f:
    ops = [line.strip() for line in f if line.strip()]

target = sys.argv[2] if len(sys.argv) > 2 else "fbgdceah"
for perm in permutations(sorted(target)):
    candidate = "".join(perm)
    if scramble(candidate, ops) == target:
        print(candidate)
        break
