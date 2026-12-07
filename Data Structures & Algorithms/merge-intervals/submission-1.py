class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda x: x[0])
        res = []
        tmp = intervals[0]
        for i in range(1, len(intervals)):
            interval = intervals[i]
            if interval[0] > tmp[1]:
                res.append(tmp)
                tmp = interval
            elif interval[0] <= tmp[1]:
                if interval[1] <= tmp[1]:
                    continue
                else:
                    tmp[0] = min(tmp[0], interval[0])
                    tmp[1] = max(tmp[1], interval[1])
        
        res.append(tmp)
        return res