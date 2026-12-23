class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        total = sum(piles)
        def dp(alice, piles):
            if not piles:
                if alice > total//2:
                    return True
                else:
                    return False
            if dp(alice + piles[0], piles[1:]) or dp(alice + piles[-1], piles[:len(piles)-1]):
                return True
            return False
        
        return dp(0,piles)
            
        