class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        res = []
        hashMap = {}

        for i in range(len(s)):
            hashMap[s[i]] = i
        
        start, target = 0,0

        for i in range(len(s)):
            target = max(target, hashMap[s[i]])
            if i == target:
                res.append(target-start+1)
                start = i + 1
        
        return res


        

        