class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        hush, stack = {}, []
        ans, tmp = 0, float('-inf')

        for i in range(len(position)):
            dst, spe = target - position[i], speed[i]
            time = dst/spe
            hush[position[i]] = time
        
        position.sort(reverse=True)
        for pos in position:
            if not stack or hush[pos] > stack[-1]:
                stack.append(hush[pos])
        return len(stack)

