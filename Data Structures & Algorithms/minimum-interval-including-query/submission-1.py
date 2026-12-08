class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort()
        #heap contains (size, end)
        copy = sorted(queries)
        heap,res = [], []
        hashMap = {}
        idx = 0
        for num in copy:
            while idx < len(intervals) and intervals[idx][0] <= num:
                size = intervals[idx][1]-intervals[idx][0]+1
                heapq.heappush(heap,(size,intervals[idx][1]))
                idx += 1
            while heap and heap[0][1] < num:
                heapq.heappop(heap)
            if heap:
                hashMap[num] = heap[0][0]
            else:
                hashMap[num] = -1
                
        for i in range(len(queries)):
            res.append(hashMap[queries[i]])
        return res
            