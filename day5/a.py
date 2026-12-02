import hashlib
import sys

with open(sys.argv[1]) as f:
    door = f.read().strip()

code = ""
i = 0
while len(code) < 8:
    digest = hashlib.md5(f"{door}{i}".encode()).hexdigest()
    if digest.startswith("00000"):
        code += digest[5]
    i += 1
print(code)
