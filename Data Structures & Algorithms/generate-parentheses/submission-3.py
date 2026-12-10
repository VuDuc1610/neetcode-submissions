class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        def backtrack(tmp, open, close):
            if len(tmp) == n*2:
                res.append(tmp)
                return
            
            if open < n:
                backtrack(tmp + "(", open + 1, close)
            
            if open > close:
                backtrack(tmp + ")", open, close + 1)

        backtrack("", 0,0)
        
        return res
            