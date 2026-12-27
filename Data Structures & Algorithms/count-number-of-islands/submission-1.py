"""
1. Select the algorithm — DFS, BFS, or Dijkstra based on the objective.
2. Set up graph representation and tracking — adjacency list or implicit grid; visited set or distance dictionary; stack, queue, or heap.
3. Traverse the graph — process current node, generate neighbors, validate neighbors, update tracking, and schedule further exploration.
4. Return the result — count, distance, cost, path, or boolean.

"""

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:#the seen basically says if 1 of the adjacent was visited
        #island is separate
        #for each iteration, add unvisited 1s
        rows, cols = len(grid), len(grid[0])#boundaries
        paths = [(1, 0), (-1, 0), (0, 1), (0, -1)]#down, up, right left
        stack = []#dfs, (r, c)
        seen = set()#index (row, col) only hold islands
        islands = 0

        for r in range(rows):#iterative of rows
            for c in range(cols):#col
                #DFS basically
                if grid[r][c] == "0": continue#currently strings
                elif (r, c) in seen: continue
                else:#val is 1 and new value
                    stack.append((r,c))#add the indexes (coordinates)
                    seen.add((r,c))
                    islands += 1#encounter a v1 that was not adjacent prior
                
                while stack:
                    y, x = stack.pop()
                    for dr, dc in paths:#need to explore neighbor of neighbors
                        # key is that we push adcanet 1s into the seen set
                        new_r = y+dr
                        new_c = x+dc
                        if (new_r, new_c) in seen: continue#if they already visited skip
                        
                        elif 0 <= new_r <= rows-1 and 0 <= new_c <= cols-1:#make sure within boundaries
                        #add adjacent land to seen so that future iterations know its adjacnet
                            if grid[new_r][new_c] == "1": 
                                stack.append((new_r, new_c))
                                seen.add((new_r, new_c))
                        else: continue
                    
        return islands
                    
                        



