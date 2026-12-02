import sys


def value(x, regs):
    return regs[x] if x in regs else int(x)


with open(sys.argv[1]) as f:
    code = [line.split() for line in f if line.strip()]

regs = {"a": 0, "b": 0, "c": 1, "d": 0}
pc = 0
while pc < len(code):
    op = code[pc]
    if op[0] == "cpy":
        regs[op[2]] = value(op[1], regs)
    elif op[0] == "inc":
        regs[op[1]] += 1
    elif op[0] == "dec":
        regs[op[1]] -= 1
    elif value(op[1], regs) != 0:
        pc += int(op[2]) - 1
    pc += 1
print(regs["a"])
