s = "roygbv"

def dist(i1, i2):
    if i1 == i2:
        return 6
    if i1 > i2:
        return 6 - i1 + i2
    else:
        return i2 - i1

at, total = "r", 0
steps = open("input").read()
while steps:
    new = max(set(steps), key=lambda i: dist(s.index(at), s.index(i)))
    total += dist(s.index(at), s.index(new))
    steps = steps[:steps.index(new)] + steps[steps.index(new) + 1:]
    at = new

print(total)