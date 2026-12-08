class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        
        pos_time = []

        for i in range(len(position)):
            time = (target - position[i]) / speed[i]
            pos_time.append((position[i], time))
        
        pos_time.sort(reverse=True)

        res = 0
        i = 0
        while i < len(pos_time):
            _, time = pos_time[i]
            j = i + 1
            while j < len(pos_time) and pos_time[j][1] <= time:
                j += 1
            res += 1
            i = j
        
        return res

