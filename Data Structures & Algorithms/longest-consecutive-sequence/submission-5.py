class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashSet = set(nums)
        ans = 0

        for num in hashSet:
            streak = 0
            cur = num

            if cur - 1 not in hashSet:
                streak = 1
                while cur + 1 in hashSet:
                    streak += 1
                    cur += 1
                ans = max(ans, streak)
            
        return ans