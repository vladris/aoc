grid = open("input").readlines()

total = 0
for i in range(len(grid)):
    for j in range(len(grid)):
        for d in range(1, len(grid) - max(i, j)):
            if grid[i][j] == grid[i + d][j] == grid[i][j + d] == grid[i + d][j + d] == '#':
                total += 1

print(total)
