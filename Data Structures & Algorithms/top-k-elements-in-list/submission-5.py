class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map, heap, ans = {}, [], []

        for num in nums:
            map[num] = 1 + map.get(num,0)
        
        for num, cur in map.items():
            heapq.heappush(heap, (cur, num))
            if len(heap) > k:
                heapq.heappop(heap)
        
        while heap:
            tmp = heapq.heappop(heap)
            ans.append(tmp[1])
        return ans
