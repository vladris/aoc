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


result = set(graph.keys())
for n in filter(lambda k: len(graph[k]) == 2, graph):
    d = dist(n)   
    mid = max(d.values()) // 2
    result &= set(filter(lambda k: d[k] == mid, d))

print(list(result)[0])
