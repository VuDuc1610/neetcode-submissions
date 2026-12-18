class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        preMap = {}
        visited = set()
        done = set()
        ans = []

        for i in range(numCourses):
            preMap[i] = []
        for crs, pre in prerequisites:
            preMap[crs].append(pre)
        
        def dfs(crs):
            if crs in done:
                return True
            if crs in visited:
                return False
            
            visited.add(crs)
            for preCrs in preMap[crs]:
                if not dfs(preCrs):
                    return False
            visited.remove(crs)
            done.add(crs)
            ans.append(crs)
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return []
        return ans