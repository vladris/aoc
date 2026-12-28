seed, start, length = open("input").read().split("\n")
seed = seed.split(":")[1].strip()
start = int(start.split(":")[1].strip()) + 100000000000000
length = int(length.split(":")[1].strip())


def at(i):
    d = i - len(seed)
    if d <= 0:
        return seed[i - 1]

    lo, hi = 1, d
    while lo < hi:
        n = (lo + hi) // 2
        if n * (n + 1) // 2 < d:
            lo = n + 1
        else:
            hi = n

    n = lo
    j = d - n * (n - 1) // 2
    return at(2 * n - j)


print("".join(at(i) for i in range(start, start + length)))
