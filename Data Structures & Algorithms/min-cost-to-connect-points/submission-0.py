class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        heap = [[0,(points[0][0], points[0][1])]]
        visited = set()
        ans = 0

        while heap:
            dist, coordinate = heapq.heappop(heap)
            x, y = coordinate[0], coordinate[1]
            if (x,y) in visited:
                continue
            visited.add((x,y))
            ans += dist

            for point in points:
                if (point[0], point[1]) not in visited:
                    distance = abs(x-point[0]) + abs(y-point[1])
                    heapq.heappush(heap, [distance,(point[0], point[1])])
        
        return ans