class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        net_cost = []
        for i in range(len(gas)):
            net_cost.append(gas[i] - cost[i])

        if sum(net_cost) < 0:
            return -1
        
        if len(net_cost) == 1:
            return 0 if net_cost[0] >= 0 else -1
        
        total = net_cost[0]
        l, r = 0, 0
        for _ in range(len(net_cost)):
            if total < 0:
                if l == 0:
                    l = len(net_cost) - 1
                else:
                    l -= 1
                total += net_cost[l]
            else:
                if r == len(net_cost) - 1:
                    r = 0
                else:
                    r += 1
                total += net_cost[r]

        return l
