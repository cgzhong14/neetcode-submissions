class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        fresh = 0
        time = 0
        ROWS = len(grid)
        COLS = len(grid[0])
        queue = deque()

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    fresh+=1
                if grid[r][c] == 2:
                    queue.append((r,c))
        
        directions = [[1,0], [0,1], [-1,0], [0,-1]]
        while fresh > 0 and queue:
            length = len(queue)
            for i in range(length):
                r,c = queue.popleft()
                for dr,dc in directions:
                    nr,nc = dr+r,dc+c
                    if 0<= nr < ROWS and 0<=nc<COLS and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        queue.append((nr,nc))
                        fresh-=1
            time+=1

        return time if fresh == 0 else -1