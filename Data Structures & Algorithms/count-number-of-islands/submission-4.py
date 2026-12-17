class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # visited can be marked inplace -1
        # so only if a new island is seen ("1"), we'd count it
        # prolly be O(visit all nodes)

        directions = [(-1,0), (1,0), (0,-1), (0,1)]
        queue = deque() # this to store the 4 islands to visit next
        count = 0

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1":
                    count += 1
                    grid[i][j] = "-1"
                    queue = deque([(i,j)])
                    
                    while queue:
                        r, c = queue.popleft()
                        for x, y in directions:
                            if 0 <= r+x < len(grid) and 0 <= c+y < len(grid[0]) and grid[r+x][c+y] == "1":
                                queue.append((r+x, c+y))
                                grid[r+x][c+y] = "-1"
        
        return count