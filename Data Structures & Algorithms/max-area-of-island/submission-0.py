class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        seen = set()#coordinates
        stack = []#store the coordinates
        direction = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        res = 0

        for r in range(rows):#exclusiv
            for c in range(cols):#each loop executes when an island is done explored since the stack becomes empty
                area = 0
                #do not process if already seen or value is 0
                if (r, c) in seen: continue
                elif grid[r][c] == 0: continue
                else:
                    seen.add((r,c))
                    stack.append((r,c))
                    area += 1
                
                while stack:
                    y, x = stack.pop()
                    for dr, dc in direction:
                        r_new = y + dr
                        c_new = x + dc
                        if (r_new, c_new) in seen: continue
                        elif 0 <= r_new <= rows-1 and 0 <= c_new <= cols-1:#additional condition when processing neighbors
                            if grid[r_new][c_new] == 1:
                                area += 1
                                seen.add((r_new, c_new))
                                stack.append((r_new, c_new))
                res = max(res, area)
        return res

        