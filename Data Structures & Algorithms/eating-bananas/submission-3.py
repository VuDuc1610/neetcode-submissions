class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def countHour(k):
            ans = 0
            for pile in piles:
                ans += pile//k
                if pile % k != 0:
                    ans += 1
            return ans
        
        l, r = 1, max(piles)
        while l < r:
            m = l + (r-l)//2
            hour = countHour(m)
            
            if hour > h:
                l = m + 1
            else:
                r = m
        return l