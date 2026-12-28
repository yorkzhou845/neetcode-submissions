from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        #multisource BFS
        #rotting fruits compound
        rows, cols = len(grid), len(grid[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        queue = deque()
        seen = set()
        time = 0 #Multiple oranges can rot simultaneously in the same minute. Store time in the queue, just like distance in Islands and Treasure.

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r, c, 0))
                    seen.add((r, c))
        while queue:
            r, c, t= queue.popleft()#every popped is rotten
            seen.add((r,c))
            time = max(time, t)#not inside the directions loop becasue if no directino are valid, still +1


            for dr, dc in directions:
                r_new = r + dr
                c_new = c + dc
                t_new = t + 1
                if 0 <= r_new <= rows-1 and 0 <= c_new <= cols-1:#valid
                    fruit = grid[r_new][c_new]
                    if fruit == 0: continue
                    elif fruit == 1:
                        grid[r_new][c_new] = 2#change to rotten
                    if not (r_new, c_new) in seen:
                        seen.add((r_new, c_new))
                        queue.append((r_new, c_new, t_new))
        for row in grid:
            for col in row:
                if col == 1:
                    return -1
        return time


                        
            

        