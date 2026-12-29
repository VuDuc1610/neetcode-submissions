class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        hush = {}
        ans, tmp = 0, float('-inf')

        for i in range(len(position)):
            dst, spe = target - position[i], speed[i]
            time = dst/spe
            hush[position[i]] = time
        
        position.sort(reverse=True)
        for pos in position:
            time = hush[pos]
            if time > tmp:
                ans += 1
            tmp = max(tmp, time)
        return ans

