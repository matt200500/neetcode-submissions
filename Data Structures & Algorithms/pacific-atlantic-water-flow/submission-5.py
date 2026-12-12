class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        self.pacific = set()
        self.atlantic = set()

        for x in range(len(heights)):
            for y in range(len(heights[x])):
                in_atlantic = False
                in_pacific = False
                if x == 0:
                    in_pacific = True
                if x == len(heights)-1:
                    in_atlantic = True
                if y == 0:
                    in_pacific = True
                if y == len(heights[0])-1:
                    in_atlantic = True

                if in_pacific:
                    self.visited = [[0] * len(heights[0]) for x in range(len(heights))]
                    self.dfs(heights,x,y,"pacific")
                if in_atlantic:
                    self.visited = [[0] * len(heights[0]) for x in range(len(heights))]
                    self.dfs(heights,x,y,"atlantic")
                
        output = []
        for x in range(len(heights)):
            for y in range(len(heights[x])):
                coordiante_tuple = (x,y)
                if coordiante_tuple in self.pacific and coordiante_tuple in self.atlantic:
                    output.append([x,y])
        return output

    def dfs(self,grid,x,y,ocean):
        current_ocean_set = set()
        if ocean == "atlantic":
            current_ocean_set = self.atlantic
        else:
            current_ocean_set = self.pacific

        if (x,y) in current_ocean_set:
            return
        
        current_ocean_set.add((x,y))

        current_height = grid[x][y]
        if x > 0 and grid[x-1][y] >= current_height and (x-1,y) not in current_ocean_set: # up
            self.dfs(grid,x-1,y,ocean)
        if y < len(grid[0]) - 1 and grid[x][y+1] >= current_height and (x,y+1) not in current_ocean_set: # right
            self.dfs(grid,x,y+1,ocean)
        if x < len(grid) - 1 and grid[x+1][y] >= current_height and (x+1,y) not in current_ocean_set: # down
            self.dfs(grid,x+1,y,ocean)
        if y > 0 and grid[x][y-1] >= current_height and (x,y-1) not in current_ocean_set: # left
            self.dfs(grid,x,y-1,ocean)
    
        
