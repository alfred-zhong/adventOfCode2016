import sys

with open(sys.argv[1]) as f:
    n = int(f.read())

power = 1
while power * 3 <= n:
    power *= 3
if n == power:
    print(n)
elif n <= 2 * power:
    print(n - power)
else:
    print(2 * n - 3 * power)
