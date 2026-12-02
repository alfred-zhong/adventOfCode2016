import sys

with open(sys.argv[1]) as f:
    n = int(f.read())

power = 1
while power * 2 <= n:
    power *= 2
print(2 * (n - power) + 1)
