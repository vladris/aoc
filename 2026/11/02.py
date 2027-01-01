program = []
for line in open("input").readlines():
    line = line.split("=")[1].strip()
    if ">" in line:
        c, y = ">", int(line.split(">")[1].strip())
        line = line.split("if")[0].strip()
    elif "<" in line:
        c, y = "<", int(line.split("<")[1].strip())
        line = line.split("if")[0].strip()
    else:
        c, y = None, None

    if line[0:3] == "acc":
        i, x = "+", int(line.split("+")[1].strip())
    else:
        i, x = "-", int(line.split("- acc")[0].strip())
    program.append((i, x, c, y))
    
def merge(rs):
    out = []
    for lo, hi in sorted(rs):
        if out and lo <= out[-1][1] + 1:
            out[-1] = out[-1][0], max(out[-1][1], hi)
        else:
            out.append((lo, hi))
    return out


def cut(rs, c, y, take):
    if c is None:
        return rs if take else []
    out = []
    for lo, hi in rs:
        if c == "<":
            lo, hi = (lo, min(hi, y - 1)) if take else (max(lo, y), hi)
        else:
            lo, hi = (max(lo, y + 1), hi) if take else (lo, min(hi, y))
        if lo <= hi:
            out.append((lo, hi))
    return out


def change(rs, i, x):
    if i == "+":
        return [(lo + x, hi + x) for lo, hi in rs]
    return [(x - hi, x - lo) for lo, hi in rs]


ranges = [(2026, 2026)]
for i, x, c, y in reversed(program):
    rs = change(ranges, i, -x if i == "+" else x)
    ranges = merge(cut(rs, c, y, True) + cut(ranges, c, y, False))

print(sum(hi - lo + 1 for lo, hi in ranges))
