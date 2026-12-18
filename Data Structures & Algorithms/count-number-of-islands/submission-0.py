class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()

        def dfs(grid,r,c):
            # Valid r,c
            if r<0 or r>len(grid)-1 or c<0 or c>len(grid[0])-1:
                return False
            if grid[r][c] == "0":
                return False
            pos = (r,c)
            if pos in visited:
                return False
            visited.add(pos)

            dfs(grid,r+1,c)
            dfs(grid,r-1,c)
            dfs(grid,r,c+1)
            dfs(grid,r,c-1)

            return True
        islandCount = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if dfs(grid,r,c):
                    islandCount +=1
        
        return islandCount
