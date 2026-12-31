class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = prices[0]
        ans = 0
        for i in range(1, len(prices)):
            tmp = prices[i]
            if tmp > buy:
                ans = max(ans, tmp-buy)
            else:
                buy = tmp
        return ans