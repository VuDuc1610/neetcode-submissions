class Solution:
    def checkValidString(self, s: str) -> bool:
        left, star = [],[]

        for i in range(len(s)):
            char = s[i]
            if char == "(":
                left.append(i)
            elif char == "*":
                star.append(i)
            else:
                if not left and not star:
                    return False
                if left:
                    left.pop()
                else:
                    star.pop()
        
        while left and star and left[-1] < star[-1]:
            left.pop()
            star.pop()
        
        if left:
            return False
        return True