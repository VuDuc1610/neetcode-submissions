class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ans, left, right = [], [1]*len(nums), [1]*len(nums)
        
        tmpL = 1
        for i in range(1, len(nums)):
            tmpL *= nums[i-1]
            left[i] = tmpL
        
        tmpR = 1
        for i in range(len(nums)-2, -1, -1):
            tmpR *= nums[i+1]
            right[i] = tmpR
        
        for i in range(len(nums)):
            ans.append(left[i]*right[i])
        return ans
