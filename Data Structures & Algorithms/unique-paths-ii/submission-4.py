class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        row = len(obstacleGrid)
        col = len(obstacleGrid[0])
        
        memo = []
        for _ in range(row):
            memo.append([-1] * col)

        def dp(i,j):
            if i == row-1 and j == col-1 and obstacleGrid[i][j] == 0:
                return 1
            if i >= row or j >= col or obstacleGrid[i][j] == 1:
                return 0
            if memo[i][j] != -1:
                return memo[i][j]
            ans = 0
            ans += dp(i+1,j) + dp(i,j+1)
            memo[i][j] = ans
            return ans

        return dp(0,0) 
            
            