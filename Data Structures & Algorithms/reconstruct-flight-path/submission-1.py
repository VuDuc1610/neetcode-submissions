class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        tickets.sort(reverse=True)
        adj = {}
        for src, dst in tickets:
            if src not in adj:
                adj[src] = [dst]
            else:
                adj[src].append(dst)

        ans = [] 
       
        def dfs(node):
            while node in adj and adj[node]:
                cur = adj[node].pop()
                dfs(cur)
            ans.append(node)
        
        dfs("JFK")
        return ans[::-1]
