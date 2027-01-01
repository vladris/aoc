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
    
val = 2026
for i, x, c, y in program:
    if c:
        if c == ">":
            if val <= y:
                continue
        elif c == "<":
            if val >= y:
                continue
    if i == "+":
        val += x
    elif i == "-":
        val = x - val

print(val)
