rels = []
for line in open("input").readlines():
    parts = line.split()
    if not parts:
        continue
    if parts[2] == "between":
        ts = [(parts[0], 2), (parts[3], -1), (parts[5], -1)]
        x, y = 0, 0
    elif parts[2] == "at":
        ts = [(parts[0], 1)]
        x, y = map(int, parts[3].split(","))
    else:
        ts = [(parts[0], 1), (parts[4], -1)]
        x, y = map(int, parts[2].split(","))

    r = {}
    for n, c in ts:
        r[n] = r.get(n, 0) + c
    r = {n: c for n, c in r.items() if c}
    rels.append((r, x, y))

def sub(r, x, y, s, u, v, n):
    a, b = r[n], s[n]
    r = {k: b * r.get(k, 0) - a * s.get(k, 0) for k in r.keys() | s.keys()}
    r = {k: c for k, c in r.items() if c}
    x, y = b * x - a * u, b * y - a * v
    return r, x, y


rows = {}
for r, x, y in rels:
    for n, (s, u, v) in rows.items():
        if n in r:
            r, x, y = sub(r, x, y, s, u, v, n)
    if not r:
        continue

    n = min(r)
    for m, (s, u, v) in rows.items():
        if n in s:
            rows[m] = sub(s, u, v, r, x, y, n)
    rows[n] = r, x, y

r, x, y = rows["SHOVEL"]
d = r["SHOVEL"]
print(f"{x // d},{y // d}")
