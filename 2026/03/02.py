grid = open("input").readlines()

trees = {(i, j) for i in range(len(grid)) for j in range(len(grid)) if grid[i][j] == '#'}

total = 0
for t in trees:
    for u in trees:
        if t == u:
            continue
        dx, dy = u[0] - t[0], u[1] - t[1]
        if (u[0] - dy, u[1] + dx) in trees and (t[0] - dy, t[1] + dx) in trees:
            total += 1

print(total // 4)
