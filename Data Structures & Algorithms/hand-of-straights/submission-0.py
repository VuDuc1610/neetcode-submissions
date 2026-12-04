class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        hashMap = {}
        for num in hand:
            hashMap[num] = hashMap.get(num, 0) + 1
        hand.sort()

        for card in hand:
            if hashMap[card] == 0:
                continue
            for i in range(groupSize):
                if card + i not in hashMap or hashMap[card+i] == 0:
                    return False
                hashMap[card+i] -= 1
        
        return True
