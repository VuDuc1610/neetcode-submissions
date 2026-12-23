class Solution:
    def maxArea(self, heights: List[int]) -> int:
        ans = 0
        l, r = 0, len(heights)-1
        while l < r:
            left, right = heights[l], heights[r]
            tmp = min(heights[l], heights[r])
            ans = max(ans, tmp*(r-l))
            if left <= right:
                l += 1
            else:
                r -= 1
        return ans