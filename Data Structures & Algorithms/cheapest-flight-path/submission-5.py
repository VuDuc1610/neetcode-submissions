class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        graph = {}
        for i in range(n):
            graph[i] = []
        
        for source, dest, price in flights:
            graph[source].append((dest, price))
        
        
        best = [float('inf')] * n
        q = deque([(src, 0)])
        cnt = 0

        while q and cnt <= k:
            for _ in range(len(q)):
                node, cost = q.popleft()

                for dest, price in graph[node]:
                    newCost = price + cost
                    if newCost < best[dest]:
                        best[dest] = newCost
                        q.append((dest, newCost))
            cnt += 1
        
        if best[dst] == float('inf'):
            return -1
        return best[dst]

