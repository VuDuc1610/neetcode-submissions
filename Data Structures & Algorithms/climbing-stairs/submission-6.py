class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {}
        def dp(i):
            if i in memo:
                return memo[i]
            if i == n:
                return 1
            if i > n:
                return 0
            ans = 0
            ans = dp(i+1) + dp(i+2)
            memo[i] = ans
            return ans
        return dp(0)
