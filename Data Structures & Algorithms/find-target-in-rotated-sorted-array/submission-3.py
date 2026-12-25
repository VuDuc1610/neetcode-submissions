class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def binarySearch(l,r):
            while l <= r:
                m = l + (r-l)//2
                if nums[m] == target:
                    return m
                elif nums[m] > target:
                    r = m - 1
                else:
                    l = m + 1
            return -1 

        l, r = 0, len(nums)-1
        while l < r:
            m = l + (r-l)//2

            if nums[m] > nums[-1]:
                l = m + 1
            else:
                r = m
        
        if nums[l] <= target <= nums[-1]:
            return binarySearch(l, len(nums)-1)
        else:
            return binarySearch(0, l-1)