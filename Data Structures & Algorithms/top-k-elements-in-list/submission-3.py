class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashMap = {}
        heap = []
        ans = []

        for i in range(len(nums)):
            hashMap[nums[i]] = 1 + hashMap.get(nums[i], 0)
        for key, cur in hashMap.items():
            heapq.heappush(heap, (cur, key))
        
        while heap:
            if len(heap) - k > 0:
                heapq.heappop(heap)
            else:
                tmp = heapq.heappop(heap)
                ans.append(tmp[1])
        
        return ans