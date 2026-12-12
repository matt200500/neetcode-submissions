class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue = deque()
        for x in range(len(grid)):
            for y in range(len(grid[0])):
                if grid[x][y] == 2:
                    queue.append((x,y))                

        total_time = 0
        while len(queue) > 0:
            next_level = []
            while len(queue) > 0:
                coordinates = queue.popleft()
                x = coordinates[0]
                y = coordinates[1]

                if x > 0 and grid[x-1][y] == 1: #up
                    grid[x-1][y] = 2
                    next_level.append((x-1,y))
                if y < len(grid[0])-1 and grid[x][y+1] == 1: #right
                    grid[x][y+1] = 2
                    next_level.append((x,y+1))
                if x < len(grid)-1 and grid[x+1][y] == 1: # down
                    grid[x+1][y] = 2
                    next_level.append((x+1,y))
                if y > 0 and grid[x][y-1] == 1: # left
                    grid[x][y-1] = 2
                    next_level.append((x,y-1))
            
            for item in next_level:
                queue.append(item)
            if len(next_level) != 0:
                total_time += 1

        for x in range(len(grid)):
            for y in range(len(grid[0])):
                if grid[x][y] == 1:
                    return -1
        return total_time
