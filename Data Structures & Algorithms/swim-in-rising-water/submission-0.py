class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        heap = [(grid[0][0], [0,0])]
        visited = set()

        while heap:
            cost, cur = heapq.heappop(heap)
            curVal = grid[cur[0]][cur[1]]
            if curVal == grid[-1][-1]:
                return cost

            if curVal in visited:
                continue
            visited.add(curVal)

            directions = [(0,1), (1,0), (-1,0), (0, -1)]
            for a, b in directions:
                r = cur[0] + a
                c = cur[1] + b
                if 0 <= r < len(grid) and 0 <= c < len(grid[0]) and grid[r][c] not in visited:
                    heapq.heappush(heap, (max(grid[r][c], cost), [r,c]))
        
        return -1