s = "roygbv"

def dist(i1, i2):
    if i1 == i2:
        return 6
    if i1 > i2:
        return 6 - i1 + i2
    else:
        return i2 - i1

steps = open("input").read()

total = 0
for c1, c2 in zip("r" + steps, steps):
    total += dist(s.index(c1), s.index(c2))

print(total)