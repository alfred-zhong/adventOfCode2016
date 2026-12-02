import sys

with open(sys.argv[1]) as f:
    nums = [int(x) for x in f.read().split()]

count = 0
for i in range(0, len(nums), 9):
    block = nums[i:i + 9]
    for c in range(3):
        sides = block[c], block[3 + c], block[6 + c]
        count += sum(sides) > 2 * max(sides)
print(count)
