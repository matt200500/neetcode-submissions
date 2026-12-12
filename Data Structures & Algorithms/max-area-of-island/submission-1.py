class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        self.max_island_length = 0
        self.current_island_length = 0
        for x in range(len(grid)):
            for y in range(len(grid[x])):
                if grid[x][y] == 1:
                    self.dfs(grid,x,y)
                    self.max_island_length = max(self.max_island_length,self.current_island_length)
                    self.current_island_length = 0
        return self.max_island_length
    
    def dfs(self,grid,x,y):
        grid[x][y] = 0
        self.current_island_length += 1
        if x > 0 and grid[x-1][y] == 1: # up
            self.dfs(grid,x-1,y)
        if y < len(grid[0]) -1 and grid[x][y+1] == 1: # right
            self.dfs(grid,x,y+1)
        if x < len(grid) -1 and grid[x+1][y] == 1: # down
            self.dfs(grid,x+1,y)
        if y > 0 and grid[x][y-1] == 1: #left
            self.dfs(grid,x,y-1)


        