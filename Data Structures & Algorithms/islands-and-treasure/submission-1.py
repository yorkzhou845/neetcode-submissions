from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        #multi source BFS because want first discovery to be shortest
        rows = len(grid)
        cols = len(grid[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        seen = set()#holds coordinates of land/treasure cells that have already been discovered. ((r,c))
        queue = deque()

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    queue.append(((r, c, 0)))#coordinates then distance
                    seen.add((r,c))#add here so adjacent treasure do not process

        
        while queue:
            r, c, d= queue.popleft()
            seen.add((r, c))#add to seen

            for dr, dc in directions:
                r_new = r + dr
                c_new = c + dc
                if 0 <= r_new <= rows-1 and 0 <= c_new <= cols-1: #valid
                    if grid[r_new][c_new] == -1: continue#no traversable so dont push neijgbors
                    #if (r_new, c_new) in seen: continue#already visited or treasure. 
                    d_new = d + abs(dr) + abs(dc)#need to add d
                    if not (r_new, c_new) in seen: 
                        grid[r_new][c_new] = d_new
                        queue.append((r_new, c_new, d_new))#dont forget to add undiscvered neigjbors
                        seen.add((r_new, c_new))#add neighbors and sitance
        
