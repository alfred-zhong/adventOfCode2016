import re
import sys
from collections import defaultdict

target = tuple(sorted(map(int, sys.argv[2:]))) or (17, 61)

bots = defaultdict(list)
outputs = {}
rules = {}

with open(sys.argv[1]) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        if line.startswith("value"):
            value, bot = map(int, re.findall(r"\d+", line))
            bots[bot].append(value)
        else:
            m = re.match(
                r"bot (\d+) gives low to (bot|output) (\d+) and high to (bot|output) (\d+)",
                line,
            )
            rules[int(m.group(1))] = (m.group(2), int(m.group(3)), m.group(4), int(m.group(5)))


def give(kind, idx, value):
    if kind == "bot":
        bots[idx].append(value)
    else:
        outputs[idx] = value


changed = True
while changed:
    changed = False
    for bot in list(bots):
        if len(bots[bot]) == 2 and bot in rules:
            low, high = sorted(bots[bot])
            del bots[bot][:]
            if (low, high) == target:
                print(bot)
            low_kind, low_idx, high_kind, high_idx = rules[bot]
            give(low_kind, low_idx, low)
            give(high_kind, high_idx, high)
            changed = True
