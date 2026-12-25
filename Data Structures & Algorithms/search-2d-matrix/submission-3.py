class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        def binarySearch(arr):
            l, r = 0, len(arr)-1
            while l <= r:
                m = l + (r-l)//2
                if target == arr[m]:
                    return True
                elif arr[m] > target:
                    r = m - 1
                else:
                    l = m + 1
            return False


        l, r = 0, len(matrix)-1

        while l <= r:
            m = l + (r-l)//2
            if matrix[m][0] <= target <= matrix[m][-1]:
                return binarySearch(matrix[m])
            elif matrix[m][-1] < target:
                l += 1
            else:
                r -= 1
        return False