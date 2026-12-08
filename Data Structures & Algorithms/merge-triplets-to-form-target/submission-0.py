class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:

        smallTripletsA = []
        smallTripletsB = []
        smallTripletsC = []


        for triplet in triplets:
            if triplet[0] <= target[0] and triplet[1] <= target[1] and triplet[2] <= target[2]:
                smallTripletsA.append(triplet[0])
                smallTripletsB.append(triplet[1])
                smallTripletsC.append(triplet[2])


        print(smallTripletsA, smallTripletsB, smallTripletsC)
        hasA = False
        hasB = False
        hasC = False

        for i in range(len(smallTripletsA)):
            if smallTripletsA[i] == target[0]:
                hasA = True
            if smallTripletsB[i] == target[1]:
                hasB = True
            if smallTripletsC[i] == target[2]:
                hasC = True
        

        return hasA and hasB and hasC

        
        #547

        #123
        #227
        #533
        #345
        #576
        #671

        #

        #Find if the number is there, then find if there is a number lower than it
