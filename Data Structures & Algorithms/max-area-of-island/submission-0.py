class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxArea = 0
        visited = set()

        def dfs(grid,r,c):
            if r < 0 or r > len(grid)-1 or c < 0 or c > len(grid[0])-1:
                return 0
            if grid[r][c] == 0:
                return 0
            pos = (r,c)
            if pos in visited:
                return 0
            visited.add(pos)

            thisTotal = 1;
            thisTotal += dfs(grid,r+1,c)
            thisTotal += dfs(grid,r-1,c)
            thisTotal += dfs(grid,r,c+1)
            thisTotal += dfs(grid,r,c-1)

            return thisTotal

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                islandCount = dfs(grid,r,c)
                maxArea = max(maxArea,islandCount)
        
        return maxArea