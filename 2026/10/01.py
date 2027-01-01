grids = open("input").read().split("\n\n")
grids = [grid.split("\n") for grid in grids]

def robots(grid):
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == "@":
                yield i, j


def to_shelter(grid, i, j):
    visited, queue = set(), [(i, j, 0)]
    while queue:
        i, j, d = queue.pop(0)
        if (i, j) in visited or grid[i][j] in "#":
            continue
        visited.add((i, j))
        if grid[i][j] == "S":
            return d
        queue += [(i + 1, j, d + 1), (i - 1, j, d + 1), (i, j + 1, d + 1), (i, j - 1, d + 1)]

total = 1
for grid in grids:
    region = 0
    for i, j in robots(grid):
        region += to_shelter(grid, i, j)
    total *= region

print(total)
