import sys

with open(sys.argv[1]) as f:
    triangles = [list(map(int, line.split())) for line in f if line.strip()]

print(sum(1 for t in triangles if sum(t) > 2 * max(t)))
