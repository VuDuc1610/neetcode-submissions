class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        res = []
        hashMap = {}

        for i in range(len(s)):
            hashMap[s[i]] = i
        
        start, idx, target = 0,0,float('-inf')

        while idx < len(s):
            if idx == target:
                res.append(idx-start+1)
                start = idx+1
                target = float('-inf')
            else:
                char = s[idx]
                target = max(target, hashMap[char])
                if idx == target:
                    res.append(idx-start+1)
                    start = idx+1
                    target = float('-inf')
            idx += 1
        
        return res


        

        