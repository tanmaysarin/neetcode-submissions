class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0
        
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        rows, cols = len(grid), len(grid[0])
        visit = set()
        area = 0

        def bfs(r, c):
            q = deque()
            visit.add((r, c))
            q.append((r, c))
            subarea = 0

            while q:
                R, C = q.popleft()
                
                for dr, dc in directions:
                    newR, newC = R + dr, C + dc
                    # print('here')

                    if (newR in range(rows) and
                        newC in range(cols) and
                        grid[newR][newC] == 1 and
                        (newR, newC) not in visit):
                        visit.add((newR, newC))
                        q.append((newR, newC))
                        subarea += 1
                
            return subarea+1
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r, c) not in visit:
                    area = max(area, bfs(r, c))
        
        return area