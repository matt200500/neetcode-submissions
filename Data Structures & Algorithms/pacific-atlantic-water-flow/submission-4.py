class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        

        self.pacific = set()
        self.atlantic = set()

        for x in range(len(heights)):
            for y in range(len(heights[x])):
                can_dfs = False
                if x == 0:
                    can_dfs = True
                    self.pacific.add((x,y))
                if x == len(heights)-1:
                    can_dfs = True
                    self.atlantic.add((x,y))
                if y == 0:
                    can_dfs = True
                    self.pacific.add((x,y))
                if y == len(heights[0])-1:
                    can_dfs = True
                    self.atlantic.add((x,y))

                if can_dfs:
                    self.visited = [[0] * len(heights[0]) for x in range(len(heights))]
                    self.dfs(heights,x,y)
                
        output = []
        for x in range(len(heights)):
            for y in range(len(heights[x])):
                coordiante_tuple = (x,y)
                if coordiante_tuple in self.pacific and coordiante_tuple in self.atlantic:
                    output.append([x,y])
        return output

    def dfs(self,grid,x,y):
        if (x,y) in self.visited:
            return
        self.visited[x][y] = 1
        current_height = grid[x][y]
        if x > 0 and grid[x-1][y] >= current_height and self.visited[x-1][y] == 0: # up
            self.add_to_set(x,y,x-1,y)
            self.dfs(grid,x-1,y)
        if y < len(grid[0]) - 1 and grid[x][y+1] >= current_height and self.visited[x][y+1] == 0: # right
            self.add_to_set(x,y,x,y+1)
            self.dfs(grid,x,y+1)
        if x < len(grid) - 1 and grid[x+1][y] >= current_height and self.visited[x+1][y] == 0: # down
            self.add_to_set(x,y,x+1,y)
            self.dfs(grid,x+1,y)
        if y > 0 and grid[x][y-1] >= current_height and self.visited[x][y-1] == 0: # left
            self.add_to_set(x,y,x,y-1)
            self.dfs(grid,x,y-1)
    
    def add_to_set(self,original_x,original_y,new_x,new_y):
        current_tuple = (original_x,original_y)
        if current_tuple in self.atlantic:
            self.atlantic.add((new_x,new_y))
        if current_tuple in self.pacific:
            self.pacific.add((new_x,new_y))
        
