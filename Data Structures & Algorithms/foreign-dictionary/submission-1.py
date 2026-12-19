class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        #indegree = {a: 3, b: 5,..}
        #graph = {a:[b,c], ...}

        #create indegree and graph first, if left word longer than right word return ""
        #if a < b -> indegree a += 1, graph[b].append(a)

        #do topological sort
        ans, indegree, graph = [],{},{}
        
        for word in words:
            for char in word:
                if char not in indegree:
                    indegree[char] = 0
                if char not in graph:
                    graph[char] = []

        for i in range(1, len(words)):
            prev, cur = words[i-1], words[i]
            diff = False
            for j in range(min(len(prev),len(cur))):
                cPrev, cCur = prev[j], cur[j]
                if cPrev == cCur:
                    continue
                else:
                    diff = True
                    indegree[cPrev] = 1 + indegree.get(cPrev,0)
                    graph[cCur].append(cPrev)
                    break
            if not diff and len(prev) > len(cur):
                return ""
        
        print(graph, indegree)

        q = deque()
        for key, cur in indegree.items():
            if cur == 0:
                q.append(key)
        
        while q:
            cur = q.popleft()
            for char in graph[cur]:
                indegree[char] -= 1
                if indegree[char] == 0:
                    q.append(char)
            ans.append(cur)
        
        if len(ans) == len(indegree):
            return "".join(ans[::-1])
        
        return ""
        