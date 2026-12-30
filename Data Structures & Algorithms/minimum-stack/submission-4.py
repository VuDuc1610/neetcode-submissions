class MinStack:

    def __init__(self):
        self.stack = []
        self.curMin = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        tmp = val
        if self.curMin:
            tmp = min(self.curMin[-1], val)
        self.curMin.append(tmp)

    def pop(self) -> None:
        self.stack.pop()
        self.curMin.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.curMin[-1]
