class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashMap = {}
        heap = []
        ans = []

        for i in range(len(nums)):
            hashMap[nums[i]] = 1 + hashMap.get(nums[i], 0)
        for key, cur in hashMap.items():
            heapq.heappush(heap, (cur, key))
            if len(heap) > k:
                heapq.heappop(heap)
        
        for cur, key in heap:
            ans.append(key)
        
        return ans