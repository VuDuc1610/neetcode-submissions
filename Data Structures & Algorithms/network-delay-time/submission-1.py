class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = {}
        for i in range(1, n+1):
            graph[i] = []
        for time in times:
            s, e, w = time[0], time[1], time[2]
            graph[s].append([e, w])
        
        heap = [(0, k)]
        visited = set()
        ans = 0

        while heap:
            cost, node = heapq.heappop(heap)
            if node in visited:
                continue
            visited.add(node)
            ans = cost

            for u, w in graph[node]:
                if u not in visited:
                    heapq.heappush(heap, (w + cost,u))
        
        if len(visited) < n:
            return -1
        
        return ans
        

