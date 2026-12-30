class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        ans = 0
        stack = [(0,heights[0])]

        for i in range(1, len(heights)):
            hei = heights[i]
            start = i
            while stack and hei <= stack[-1][1]:
                prevIdx, prevHei = stack.pop()
                area = (i-prevIdx)*prevHei
                ans = max(ans, area)
                start = prevIdx
            stack.append((start, hei))
        
        while stack:
            start, hei = stack.pop()
            area = (len(heights)-start)*hei
            ans = max(area, ans)
        return ans