class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {}
        def dp(i):
            if i == n:
                return 1
            if i > n:
                return 0
            if i in memo:
                return memo[i]
            
            ans = dp(i+1) + dp(i+2)
            memo[i] = ans
            return ans
        
        return dp(0)