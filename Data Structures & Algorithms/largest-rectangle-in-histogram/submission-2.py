class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        ans = 0
        stack = [(0,heights[0])]

        for i in range(1, len(heights)):
            hei = heights[i]
            if hei > stack[-1][1]:
                stack.append((i, hei))
            else:
                tmpIdx = i
                while stack and hei <= stack[-1][1]:
                    area = (i-stack[-1][0])*stack[-1][1]
                    ans = max(ans, area)
                    tmpIdx = stack[-1][0]
                    stack.pop()
                stack.append((tmpIdx, hei))
        
        while stack:
            area = (len(heights)-stack[-1][0])*stack[-1][1]
            ans = max(area, ans)
            stack.pop()
        return ans