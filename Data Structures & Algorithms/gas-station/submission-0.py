class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        
        if sum(gas)<sum(cost):
            return -1

        curr_gas=0
        curr_start=0
        n=len(gas)
        for i in range(n):
            curr_gas += gas[i]-cost[i]
            if curr_gas<0:
                curr_start=i+1
                curr_gas=0
        return curr_start