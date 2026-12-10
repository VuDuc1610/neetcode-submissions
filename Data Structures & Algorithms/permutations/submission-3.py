class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans = []
        def backtrack(nums, tmp):
            if not nums:
                ans.append(tmp[:])
            for i in range(len(nums)):
                num = nums[i]
                tmp.append(num)
                backtrack(nums[:i]+nums[i+1:], tmp)
                tmp.pop()
        
        backtrack(nums, [])
        return ans