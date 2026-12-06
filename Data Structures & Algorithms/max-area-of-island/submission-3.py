class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0

        directions = [[1,0],[-1,0],[0,-1],[0,1]]
        ROWS = len(grid)
        COLS = len(grid[0])
        maxArea = 0

        def bfs(r,c):
            queue = deque()
            queue.append((r,c))
            grid[r][c] = 0
            count = 1
            while queue:
                row,col = queue.popleft()
                for dr,dc in directions:
                    nr,nc = dr+row,dc+col
                    if 0<=nr<ROWS and 0<=nc<COLS and grid[nr][nc] == 1:
                        grid[nr][nc] = 0
                        queue.append((nr,nc))
                        count+=1
            return count  

        

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    counts = bfs(r,c)
                    print(counts)
                    maxArea = max(maxArea,counts)
        return maxArea