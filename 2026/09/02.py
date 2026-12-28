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

adj = {p: [(p + d, a, b) for d, a, b in dirs if p + d in opts] for p in opts}
for p in opts:
    mask = sum(a for _, a, _ in adj[p])
    opts[p] = tuple(c for c in opts[p] if c & mask == c)

trail = []


def put(p, cs):
    trail.append((p, opts[p]))
    opts[p] = cs


def root(par, p):
    while par[p] != p:
        par[p] = par[par[p]]
        p = par[p]
    return p


def build(todo):
    while True:
        while todo:
            p = todo.pop()
            cs = opts[p]
            for q, a, b in adj[p]:
                on = any(c & b for c in opts[q])
                off = any(not c & b for c in opts[q])
                cs = tuple(c for c in cs if (on if c & a else off))
            if not cs:
                return False
            if cs != opts[p]:
                put(p, cs)
                todo.extend(q for q, _, _ in adj[p])

        par = {p: p for p in opts}
        size = {p: 1 for p in opts}
        for p, cs in opts.items():
            mask = cs[0]
            for c in cs[1:]:
                mask &= c
            for q, a, _ in adj[p]:
                if p < q and mask & a:
                    u, v = root(par, p), root(par, q)
                    if u == v:
                        if size[u] != len(opts):
                            return False
                    else:
                        if size[u] < size[v]:
                            u, v = v, u
                        par[v] = u
                        size[u] += size[v]

        for p, cs in opts.items():
            if len(cs) == 1:
                continue
            keep = []
            for c in cs:
                a, b = [q for q, d, _ in adj[p] if c & d]
                u, v = root(par, a), root(par, b)
                if u != v or size[u] + (root(par, p) != u) == len(opts):
                    keep.append(c)
            if not keep:
                return False
            if len(keep) != len(cs):
                put(p, tuple(keep))
                todo.append(p)
                todo.extend(q for q, _, _ in adj[p])
        if not todo:
            return True


def solve():
    stack, todo = [], list(opts)
    while True:
        if build(todo):
            p = min((p for p in opts if len(opts[p]) > 1),
                    key=lambda p: len(opts[p]), default=None)
            if p is None:
                return
            cs = opts[p]
            stack.append((len(trail), p, list(cs[1:])))
            put(p, (cs[0],))
            todo = [p] + [q for q, _, _ in adj[p]]
            continue

        while stack:
            k, p, cs = stack[-1]
            while len(trail) > k:
                q, old = trail.pop()
                opts[q] = old
            if cs:
                put(p, (cs.pop(),))
                todo = [p] + [q for q, _, _ in adj[p]]
                break
            stack.pop()


solve()

print(sum((p // w + (p % w - 1) * 1000) * times[cs[0]] for p, cs in opts.items()))
