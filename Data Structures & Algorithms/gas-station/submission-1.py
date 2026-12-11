class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        


        #1,2,3,4
        #2,2,4,1
        #-1,0,-1,3 (starting point is where the number stays positive?)


        #1,2,3
        #2,3,2
        #-1,-1,1

        difference = [gas[i]- cost[i] for i in range(len(cost))]
        
        if sum(difference) < 0:
             return -1

        start = 0
        currSum = 0

        for i, diff in enumerate(difference):

            currSum += diff

            if currSum < 0:
                currSum = 0
                start = i + 1

        return start


            






        #brute force:

        # for i, station in enumerate(gas):
        #     currGas = station
        #     j = i
        #     while currGas > 0:
        #         if j % len(gas) == i:
        #             return i
        #         currGass
        #         j += 1
        #         currGas -= cost[j % len(gas)]


             


        #greedy...