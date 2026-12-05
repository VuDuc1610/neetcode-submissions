class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        res = [0]*3

        for triplet in triplets:
            skip = False
            for i in range(3):
                if triplet[i] > target[i]:
                    skip = True
                    break
            if not skip:
                for i in range(3):
                    res[i] = max(res[i], triplet[i])
                if res == target:
                    return True
        
        return res == target