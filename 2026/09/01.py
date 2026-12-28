grid = open("input").read().splitlines()
grid = ["#" * (len(grid[0]) + 2)] + ["#" + row + "#" for row in grid] + ["#" * (len(grid[0]) + 2)]
w = len(grid[0])

shapes = {"|": 5, "-": 10, "F": 6, "7": 12, "L": 3, "J": 9}
times = {5: 2, 10: 3, 6: 5, 12: 7, 3: 11, 9: 13}
dirs = [(-w, 1, 4), (1, 2, 8), (w, 4, 1), (-1, 8, 2)]
opts = {}
for p, c in enumerate("".join(grid)):
    if c != "#":
        opts[p] = tuple(shapes.values()) if c == "." else (shapes[c],)

todo = list(opts)
while todo:
    p = todo.pop()
    cs = opts[p]
    for d, a, b in dirs:
        ns = opts.get(p + d, (0,))
        on = any(c & b for c in ns)
        off = any(not c & b for c in ns)
        cs = tuple(c for c in cs if (on if c & a else off))
    if cs != opts[p]:
        opts[p] = cs
        todo.extend(p + d for d, _, _ in dirs if p + d in opts)

print(sum((p // w + (p % w - 1) * 1000) * times[cs[0]]
          for p, cs in opts.items() if len(cs) == 1))
