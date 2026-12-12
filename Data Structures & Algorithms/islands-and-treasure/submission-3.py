class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        queue = deque()

        for x in range(len(grid)):
            for y in range(len(grid[x])):
                if grid[x][y] == 0:
                    queue.append((x,y))
        
        while queue:
            coordinates = queue.popleft()
            x = coordinates[0]
            y = coordinates[1]

            if x > 0 and grid[x-1][y] != 0 and grid[x-1][y] == 2147483647: # up
                queue.append((x-1,y))
                grid[x-1][y] = grid[x][y]+1
            if y < len(grid[0]) -1 and grid[x][y+1] != 0 and grid[x][y+1] == 2147483647: #right
                queue.append((x,y+1))
                grid[x][y+1] = grid[x][y]+1

            if x < len(grid)-1 and grid[x+1][y] != 0 and grid[x+1][y] == 2147483647: # down
                queue.append((x+1,y))
                grid[x+1][y] = grid[x][y]+1

            if y > 0 and grid[x][y-1] != 0 and grid[x][y-1] == 2147483647: #left
                queue.append((x,y-1))
                grid[x][y-1] = grid[x][y]+1

        


        