class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
            return -1

        tmp, tmpCost, idx = 0,0,0
        while idx < len(gas)-1:
            for i in range(idx, len(gas)):
                tmp += gas[i]
                tmpCost += cost[i]
                if tmp < tmpCost:
                    tmp, tmpCost = 0,0
                    idx = i + 1
                    break
                if i == len(gas)-1:
                    return idx
        return len(gas)-1