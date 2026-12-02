import sys

with open(sys.argv[1]) as f:
    code = [line.split() for line in f if line.strip()]

WANTED = 10


def value(regs, x):
    return regs[x] if x in regs else int(x)


def runs_cleanly(start):
    regs = {"a": start, "b": 0, "c": 0, "d": 0}
    pc = 0
    outputs = []
    steps = 0
    while 0 <= pc < len(code) and len(outputs) < WANTED and steps < 5_000_000:
        op = code[pc]
        if op[0] == "cpy":
            if op[2] in regs:
                regs[op[2]] = value(regs, op[1])
        elif op[0] == "inc":
            regs[op[1]] += 1
        elif op[0] == "dec":
            regs[op[1]] -= 1
        elif op[0] == "jnz":
            if value(regs, op[1]) != 0:
                pc += value(regs, op[2]) - 1
        elif op[0] == "out":
            outputs.append(value(regs, op[1]))
        pc += 1
        steps += 1
    return outputs == [i % 2 for i in range(len(outputs))] and len(outputs) == WANTED


start = 1
while not runs_cleanly(start):
    start += 1
print(start)
