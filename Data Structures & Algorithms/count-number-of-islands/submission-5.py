class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        dir = [(-1,0), (1,0), (0,-1), (0,1)]
        count = 0

        def dfs(r, c):
            if r < 0 or r >= len(grid) or c < 0 or c >= len(grid[0]) or grid[r][c] == "0":
                return
            grid[r][c] = "0"
            for x, y in dir:
                dfs(r+x, c+y)

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1":
                    count += 1
                    dfs(i, j)

        return count