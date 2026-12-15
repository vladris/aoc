import itertools

lines = open("input").readlines()
    
def match(line, code):
    for lc, cc in zip(line, itertools.cycle(code)):
        if lc != "?" and lc != cc:
            return False
    return True


def solve(line):
    queue = ["r", "o", "y", "g", "b", "v"]
    while True:
        p = queue.pop(0)

        if match(line, p):
            return len(p)

        if match(line[:len(p)], p):
            for c in "roygbv":
                queue.append(p + c)


print(sum(solve(line.strip()) for line in lines))
