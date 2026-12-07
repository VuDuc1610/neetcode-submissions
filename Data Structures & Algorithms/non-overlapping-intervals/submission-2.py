class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x:x[1])
        end = float('-inf')
        res = 0

        for interval in intervals:
            if interval[0] >= end:
                end = interval[1]
                continue
            else:
                print(interval)
                res += 1
        
        return res