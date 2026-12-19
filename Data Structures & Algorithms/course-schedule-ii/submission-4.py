class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        #topological sort order:
        #1. create graph
        #2. create a queue and store all of the indegree 0 to it first
        #3. pop each node, work with it, add new node if their new indegree value is 0

        graph = {}
        indegree = [0]*numCourses
        ans = []

        for i in range(numCourses):
            graph[i] = []
        for crs, pre in prerequisites:
            graph[pre].append(crs)
            indegree[crs] += 1
        
        q = deque()
        for i in range(len(indegree)):
            if indegree[i] == 0:
                q.append(i)
        
        print(q)
        
        while q:
            cur = q.popleft()
            for crs in graph[cur]:
                indegree[crs] -= 1
                if indegree[crs] == 0:
                    q.append(crs)
            ans.append(cur)
        
        if len(ans) == numCourses:
            return ans[::]
        return []