import hashlib
import sys

with open(sys.argv[1]) as f:
    door = f.read().strip()

code = ["_"] * 8
filled = 0
i = 0
while filled < 8:
    digest = hashlib.md5(f"{door}{i}".encode()).hexdigest()
    if digest.startswith("00000") and digest[5] in "01234567":
        pos = int(digest[5])
        if code[pos] == "_":
            code[pos] = digest[6]
            filled += 1
    i += 1
print("".join(code))
