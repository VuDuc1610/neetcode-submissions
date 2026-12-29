class Solution:

    def encode(self, strs: List[str]) -> str:
        for i in range(len(strs)):
            strs[i] = str(len(strs[i])) + "#" + strs[i]
        print("".join(strs))
        return "".join(strs)

    def decode(self, s: str) -> List[str]:
        ans, i = [], 0
        while i < len(s):
            end = 1
            while s[i+end] != "#":
                end += 1
            num = int(s[i:i+end])
            tmp = s[i+end+1:i+end+1+num]
            ans.append(tmp)
            i += num + 1 + end
        return ans
