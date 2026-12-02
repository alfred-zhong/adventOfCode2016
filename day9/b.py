import sys


def length(s):
    total = 0
    i = 0
    while i < len(s):
        if s[i] == "(":
            j = s.index(")", i)
            a, b = map(int, s[i + 1:j].split("x"))
            total += b * length(s[j + 1:j + 1 + a])
            i = j + 1 + a
        else:
            total += 1
            i += 1
    return total


with open(sys.argv[1]) as f:
    data = "".join(f.read().split())
print(length(data))
