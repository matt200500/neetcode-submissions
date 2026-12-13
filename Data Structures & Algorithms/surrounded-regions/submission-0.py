class Solution:
    def solve(self, board: List[List[str]]) -> None:
        self.touching_outside = set()
        all_os = []
        for x in range(len(board)):
            for y in range(len(board[x])):
                cell_value = board[x][y]
                if cell_value == "O":
                    all_os.append((x,y))
                if cell_value == "O" and (x == 0 or x == len(board)-1 or y == 0 or y == len(board[x])-1):
                    self.dfs(board,x,y)
        
        for coordinates in all_os:
            x = coordinates[0]
            y = coordinates[1]
            if (coordinates not in self.touching_outside):
                board[x][y] = "X"

    
    def dfs(self,grid,x,y):
        if (x,y) in self.touching_outside:
            return
        
        self.touching_outside.add((x,y))

        if x > 0 and grid[x-1][y] == "O":
            self.dfs(grid,x-1,y)
        if y < len(grid[x])-1 and grid[x][y+1] == "O":
            self.dfs(grid,x,y+1)
        if x < len(grid)-1 and grid[x+1][y] == "O":
            self.dfs(grid,x+1,y)
        if y > 0 and grid[x][y-1] == "O":
            self.dfs(grid,x,y-1)
        

