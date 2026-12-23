class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        for operation in operations:
            if operation == "D":
                tmp = stack[-1]
                stack.append(tmp*2)
            elif operation == "C":
                tmp = stack.pop()
            elif operation == "+":
                tmp1, tmp2 = stack[-1], stack[-2]
                stack.append(tmp1+tmp2)
            else:
                stack.append(int(operation))
        return sum(stack)
