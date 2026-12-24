class Solution:
    def integerBreak(self, n: int) -> int:
        if n <= 3:
            return n-1
        memo = {}
        def dp(i, ans):
            if i == n:
                return ans
            if i > n:
                return float('-inf')
            if (i,ans) in memo:
                return memo[(i,ans)]
            best = 0
            best = max(best,dp(i+2, ans*2), dp(i+3,ans*3))
            memo[(i,ans)] = best
            return best
        
        return dp(0,1)
            
        