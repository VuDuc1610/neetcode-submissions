class Solution:
    def longestPalindrome(self, s: str) -> int:
        my_map = {}
        for char in s:
            my_map[char] = 1 + my_map.get(char, 0)
        count = 0
        isOne = False
        for key, val in my_map.items():
            if val % 2 == 0:
                count += val
            else:
                count += val - 1
                isOne = True
        if isOne:
            count += 1
        return count
