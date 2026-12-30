m, n = map(int, input().split())
grid = []
for _ in range(m):
    grid.append(list(map(int, input().split())))
visited = [[False] * n for _ in range(m)]
directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
def dfs(i, j):
    visited[i][j] = True
    area = 1
    for di, dj in directions:
        ni = i + di
        nj = j + dj

        if (0 <= ni < m and 0 <= nj < n
                and grid[ni][nj] == 1
                and not visited[ni][nj]):
            area += dfs(ni, nj)
    return area
crater_fields = 0
largest_area = 0
for i in range(m):
    for j in range(n):
        if grid[i][j] == 1 and not visited[i][j]:
            crater_fields += 1
            area = dfs(i, j)
            largest_area = max(largest_area, area)
print(crater_fields, largest_area)
