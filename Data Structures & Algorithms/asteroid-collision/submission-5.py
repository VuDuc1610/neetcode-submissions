class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for ast in asteroids:
            if ast > 0:
                stack.append(ast)
            else:
                while stack and stack[-1] > 0 and abs(ast) > stack[-1]:
                    stack.pop()
                if stack and stack[-1] == abs(ast):
                    stack.pop()
                else:
                    if not stack or stack[-1] < 0:
                        stack.append(ast)
                        continue
        return stack