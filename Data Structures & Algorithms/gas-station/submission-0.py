class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        curr_gas = 0
        start = 0

        if sum(gas) < sum(cost):    # we will already know if the trip is even possible or not
            return -1
        for i in range(len(gas)):
            curr_gas += gas[i] - cost[i]
            if curr_gas < 0:    #IF on further iterations we still can't reach back to the index
                start = i + 1
                curr_gas = 0
        return start