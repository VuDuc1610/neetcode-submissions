class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        fresh = 0
        q = deque()

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    fresh += 1
                elif grid[i][j] == 2:
                    q.append([i,j])
        
        if not q and not fresh:
            return 0
            
        ans = 0
        directions = [(1,0), (0,1), (-1,0), (0,-1)]
        
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                for a, b in directions: 
                    nr = r + a
                    nc = c + b
                    if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] == 1 and [nr, nc] not in q:
                        q.append([nr, nc])
                        grid[nr][nc] = 2
                        fresh -= 1 
            ans += 1

        if fresh == 0:
            return ans - 1
        return -1
        
