class Solution:
    def myPow(self, x: float, n: int) -> float:
        def recursive(x,n):
            if x == 0:
                return 0
            if n == 0:
                return 1
            
            res = recursive(x*x, n//2)

            if n % 2 == 0:
                return res
            return x*res

        res = recursive(x,abs(n))
        if n < 0:
            return 1/res
        return res