class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        def binarySearch(l,r):
            while l <= r:
                m = l + (r-l)//2
                if nums[m] == target:
                    return True
                elif nums[m] > target:
                    r = m-1
                else:
                    l = m+1
            return False
        
        end = len(nums)-1
        while end > 0 and nums[end] == nums[0]:
            end -= 1
        i,j = 0, end
        while i < j:
            m = i + (j-i)//2
            if nums[m] > nums[j]:
                i = m+1
            else:
                j = m

        if target > nums[end]:
            return binarySearch(0,i-1)
        return binarySearch(i,end)
        