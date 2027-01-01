grids = [grid.splitlines() for grid in open("input").read().strip().split("\n\n")]


def solve(grid):
    w = len(grid[0])
    cells = {i * w + j for i, row in enumerate(grid) for j, c in enumerate(row) if c != "#"}
    rs = tuple(i * w + j for i, row in enumerate(grid) for j, c in enumerate(row) if c == "@")
    ss = {i * w + j for i, row in enumerate(grid) for j, c in enumerate(row) if c == "S"}
    moves = {p: tuple(p + d if p + d in cells else p for d in (w, -1, -w, 1)) for p in cells}

    dist, queue = {p: 0 for p in ss}, list(ss)
    for p in queue:
        for q in moves[p]:
            if q not in dist:
                dist[q] = dist[p] + 1
                queue.append(q)

    needs = []
    for d in (w, -1, -w, 1):
        ds, queue = {p: 0 for p in ss}, list(ss)
        for p in queue:
            for q in moves[p]:
                n = ds[p] + (p - q == d)
                if n < ds.get(q, len(cells) + 1):
                    ds[q] = n
                    queue.append(q)
        needs.append(ds)

    def bound(ps):
        return max(max(dist[p] for p in ps),
                   sum(max(ds[p] for p in ps) for ds in needs))

    seen, queue = {rs: 0}, {bound(rs): [(rs, 0)]}
    while queue:
        f = min(queue)
        ps, n = queue[f].pop()
        if not queue[f]:
            del queue[f]
        if seen[ps] != n:
            continue
        if all(p in ss for p in ps):
            return n
        for d in range(4):
            qs = tuple(moves[p][d] for p in ps)
            while len(set(qs)) < len(qs):
                blocked = {q for q in qs if qs.count(q) > 1}
                qs = tuple(p if q in blocked else q for p, q in zip(ps, qs))
            if n + 1 < seen.get(qs, n + 2):
                seen[qs] = n + 1
                queue.setdefault(n + 1 + bound(qs), []).append((qs, n + 1))


total = 1
for grid in grids:
    total *= solve(grid)
print(total)
