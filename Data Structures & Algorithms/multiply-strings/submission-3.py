class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"
        res = [0]*(len(num1)+len(num2))
       
        for i in range(len(num2)-1, -1, -1):
            for j in range(len(num1)-1, -1, -1):
                c1 = int(num1[j])
                c2 = int(num2[i])
                tmp = c1*c2 + res[i+j+1]
                res[i+j+1] = tmp % 10
                res[i+j] += tmp //10
        idx = 0
        while idx < len(res) and res[idx] == 0:
            idx += 1
        digits = []
        for i in range(idx, len(res)):
            digits.append(str(res[i]))
        return "".join(digits)
        