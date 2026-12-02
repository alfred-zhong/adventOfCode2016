import sys

with open(sys.argv[1]) as f:
    data = f.read().strip()

length = int(sys.argv[2]) if len(sys.argv) > 2 else 35651584

while len(data) < length:
    flipped = data[::-1].translate(str.maketrans("01", "10"))
    data = data + "0" + flipped
data = data[:length]
while len(data) % 2 == 0:
    data = "".join(
        "1" if data[i] == data[i + 1] else "0" for i in range(0, len(data), 2)
    )
print(data)
