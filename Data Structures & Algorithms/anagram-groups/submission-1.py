class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = []
        hashMap = {}
        for string in strs:
            sortedStr = "".join(sorted(string))
            if sortedStr not in hashMap:
                hashMap[sortedStr] = [string]
            else:
                hashMap[sortedStr].append(string)
        for val in hashMap.values():
            ans.append(val)
        return ans