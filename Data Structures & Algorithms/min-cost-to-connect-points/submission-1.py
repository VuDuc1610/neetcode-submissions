class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        heap = [(0,0)]
        visited = set()
        ans = 0

        while heap:
            dist, i = heapq.heappop(heap)
            if i in visited:
                continue
            visited.add(i)
            ans += dist

            x, y = points[i][0],points[i][1]
            for j in range(len(points)):
                if j not in visited:
                    distance = abs(x-points[j][0]) + abs(y-points[j][1])
                    heapq.heappush(heap, (distance, j))
        
        return ans