class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        arr, ans = [], 0
        def backtrack(tmp, i):
            if i == len(nums):
                arr.append(tmp[:])
                return

            tmp.append(nums[i])
            backtrack(tmp, i+1)

            tmp.remove(nums[i])
            backtrack(tmp, i+1)
        
        backtrack([],0)
        for array in arr:
            tmp = 0
            for num in array:
                tmp ^= num
            ans += tmp
        return ans