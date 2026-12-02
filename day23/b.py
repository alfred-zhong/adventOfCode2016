import sys

regs = {"a": 12, "b": 0, "c": 0, "d": 0}
if len(sys.argv) > 2:
    regs["a"] = int(sys.argv[2])

with open(sys.argv[1]) as f:
    code = [line.split() for line in f if line.strip()]


def value(x):
    return regs[x] if x in regs else int(x)


def accelerate(pc):
    n = len(code)
    if pc + 2 < n:
        o0, o1, o2 = code[pc], code[pc + 1], code[pc + 2]
        if (
            o0[0] == "inc" and o1[0] == "dec" and o2[0] == "jnz"
            and o2[1] == o1[1] and o2[2] == "-2"
            and o0[1] in regs and o1[1] in regs and regs[o1[1]] >= 0
        ):
            regs[o0[1]] += regs[o1[1]]
            regs[o1[1]] = 0
            return pc + 3
        if (
            o0[0] == "dec" and o1[0] == "inc" and o2[0] == "jnz"
            and o2[1] == o0[1] and o2[2] == "-2"
            and o0[1] in regs and o1[1] in regs and regs[o0[1]] >= 0
        ):
            regs[o1[1]] += regs[o0[1]]
            regs[o0[1]] = 0
            return pc + 3
    if pc + 5 < n:
        o0, o1, o2, o3, o4, o5 = code[pc:pc + 6]
        if (
            o0[0] == "cpy" and o1[0] == "inc" and o2[0] == "dec" and o3[0] == "jnz"
            and o3[1] == o2[1] and o3[2] == "-2"
            and o4[0] == "dec" and o5[0] == "jnz" and o5[1] == o4[1] and o5[2] == "-5"
            and o0[2] in regs and o1[1] in regs and o4[1] in regs
            and len({o0[2], o1[1], o4[1]}) == 3
            and value(o0[1]) >= 0 and regs[o4[1]] >= 0
        ):
            regs[o1[1]] += value(o0[1]) * regs[o4[1]]
            regs[o4[1]] = 0
            regs[o2[1]] = 0
            return pc + 6
    return None


pc = 0
while 0 <= pc < len(code):
    nxt = accelerate(pc)
    if nxt is not None:
        pc = nxt
        continue
    op = code[pc]
    if op[0] == "cpy":
        if op[2] in regs:
            regs[op[2]] = value(op[1])
    elif op[0] == "inc":
        if op[1] in regs:
            regs[op[1]] += 1
    elif op[0] == "dec":
        if op[1] in regs:
            regs[op[1]] -= 1
    elif op[0] == "jnz":
        if value(op[1]) != 0:
            pc += value(op[2]) - 1
    elif op[0] == "tgl":
        target = pc + value(op[1])
        if 0 <= target < len(code):
            ins = code[target]
            if len(ins) == 2:
                ins[0] = "dec" if ins[0] == "inc" else "inc"
            else:
                ins[0] = "cpy" if ins[0] == "jnz" else "jnz"
    pc += 1
print(regs["a"])
