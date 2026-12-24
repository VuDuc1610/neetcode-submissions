class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        total, globalMax, curMax, globalMin, curMin = 0, nums[0], 0, nums[0], 0

        for num in nums:
            total += num
            curMax = max(curMax + num, num)
            globalMax = max(curMax, globalMax)
            curMin = min(curMin + num, num)
            globalMin = min(curMin, globalMin)
        
        if globalMax < 0: #not a single positive number in the arr
            return globalMax
        ans = max(total-globalMin, globalMax)
        return ans
            