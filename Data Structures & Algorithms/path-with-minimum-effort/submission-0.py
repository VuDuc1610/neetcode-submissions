class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        heap = [(0,(0,0))]
        visited = set()

        while heap:
            cost, cur = heapq.heappop(heap)
            r, c = cur[0], cur[1]
            print(cost, r, c)
            if r == len(heights)-1 and c == len(heights[0])-1:
                return cost
            if cur in visited:
                continue
            visited.add(cur)
            
            directions = [(0,1), (1,0), (-1,0), (0,-1)]
            for a,b in directions:
                nr = r + a
                nc = c + b
                if 0 <= nr < len(heights) and 0 <= nc < len(heights[0]) and (nr,nc) not in visited:
                    diff = abs(heights[nr][nc]-heights[r][c])
                    heapq.heappush(heap, (max(cost, diff), (nr, nc)))

        return -1 