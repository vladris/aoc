from collections import defaultdict

graph = defaultdict(set)
for line in open("input").readlines():
    n, l = line.split("-")
    for l in l.strip().split(","):
        graph[int(n)].add(int(l))
        graph[int(l)].add(int(n))
    

def dist(n):
    dist, queue = {}, [(n, 0)]
    while queue:
        i, d = queue.pop(0)
        if i in dist:
            continue
        dist[i] = d
        queue += [(j, d + 1) for j in graph[i]]
    return dist


def circle(x, y, r):
    for i in range(x - r, x + r + 1):
        for j in range(y - r, y + r + 1):
            if abs(x - i) + abs(y - j) == r:
                yield i, j


t, d, c = -1, dist(7), [(47, 30), (29, 59), (56, 35)]

for n in graph.keys() - {1, 2, 3}:
    d = dist(n)
    s = set(circle(*c[0], d[1])) & set(circle(*c[1], d[2])) & set(circle(*c[2], d[3]))
    if len(s) == 1:
        c.append(list(s)[0])
        t = n
        break
    
d = dist(2026)

s = set(circle(*c[0], d[1])) & set(circle(*c[1], d[2])) & set(circle(*c[2], d[3])) & set(circle(*c[3], d[n]))
x, y = list(s)[0]
print(f"{x},{y}")
