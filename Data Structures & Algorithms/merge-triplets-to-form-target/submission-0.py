class Solution:
    def mergeTriplets(self, triplets: list[list[int]], target: list[int]) -> bool:
        

        res = [0, 0, 0]

        for triplet in triplets:
            if res[0] == 1 and res[1] == 1 and res[2] == 1:
                return True

            a, b, c = triplet

            if a == target[0]:
                if b <= target[1] and c <= target[2]:
                    res[0] = 1
                
            if b == target[1]:
                if a <= target[0] and c <= target[2]:
                    res[1] = 1
                
            if c == target[2]:
                if b <= target[1] and a <= target[0]:
                    res[2] = 1

        return (res[0] == 1 and res[1] == 1 and res[2] == 1)