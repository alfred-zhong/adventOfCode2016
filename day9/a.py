import sys

with open(sys.argv[1]) as f:
    data = "".join(f.read().split())

i = 0
length = 0
while i < len(data):
    if data[i] == "(":
        j = data.index(")", i)
        a, b = map(int, data[i + 1:j].split("x"))
        length += a * b
        i = j + 1 + a
    else:
        length += 1
        i += 1
print(length)
